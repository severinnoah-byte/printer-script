import re
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By


class ImprimanteScraper:
    def __init__(self, html_content, driver=None):
        self.html_content = html_content
        self.soup = BeautifulSoup(html_content, "html.parser")
        self.driver = driver

    @staticmethod
    def _nettoyer(texte):
        return re.sub(r"[\s\u00a0]+", " ", texte or "").strip()

    def recuperer_nom(self):
        # 1. Cible exacte : <ul class="list-inline form-fields"> contenant <li class="label"><label>Nom</label></li>
        for ul in self.soup.find_all("ul", class_=re.compile(r"\bform-fields\b")):
            li_label = ul.find("li", class_=re.compile(r"\blabel\b"))
            if not li_label:
                continue

            label = li_label.find("label")
            if not label:
                continue

            if self._nettoyer(label.get_text(" ", strip=True)).lower() not in ("nom", "name"):
                continue

            suivant = li_label.find_next_sibling("li")
            if suivant:
                champ = suivant.find(["input", "select", "textarea"])
                if champ and champ.get("value"):
                    return self._nettoyer(champ.get("value"))
                val = self._nettoyer(suivant.get_text(" ", strip=True))
                if val:
                    return val

            for li in ul.find_all("li", recursive=False):
                if li is li_label or li.find("label"):
                    continue
                val = self._nettoyer(li.get_text(" ", strip=True))
                if val:
                    return val

        # 2. Repli : tout <label> exact "Nom" / "Name" suivi d'un <li> frère
        for label in self.soup.find_all("label"):
            if self._nettoyer(label.get_text(" ", strip=True)).lower() in ("nom", "name"):
                li_parent = label.find_parent("li")
                suivant = li_parent.find_next_sibling("li") if li_parent else None
                if suivant:
                    val = self._nettoyer(suivant.get_text(" ", strip=True))
                    if val:
                        return val

        return None

    def recuperer_cases(self, *noms):
        """Renvoie {name: True (cochée), False (décochée) ou None (introuvable)}."""
        resultats = {}
        for nom in noms:
            cases = self.driver.find_elements(By.NAME, nom) if self.driver else []
            resultats[nom] = cases[0].is_selected() if cases else None
        return resultats

    def lister_protocoles(self):
        """Renvoie le name de tous les protocoles de la page (sans _WIRELESS)."""
        selecteur = "input[type='checkbox'][for='protocol'], input[type='checkbox'][for='protocol_wireless']"
        noms = [c.get_attribute("name") for c in self.driver.find_elements(By.CSS_SELECTOR, selecteur)]
        # dict.fromkeys supprime les doublons en gardant l'ordre de la page
        return list(dict.fromkeys(n.removesuffix("_WIRELESS") for n in noms if n))

    def recuperer_libelle(self, name):
        """Renvoie le texte du dernier <td> de la ligne (ex. "ARP")."""
        xpath = f"//input[@name='{name}' or @name='{name}_WIRELESS']/ancestor::tr[1]/td[last()]"
        cellules = self.driver.find_elements(By.XPATH, xpath)
        if not cellules:
            return name
        return self._nettoyer(cellules[0].get_attribute("textContent"))

    def recuperer_protocoles(self):
        """Renvoie une liste de tuples (libellé, filaire, wifi)."""
        etats = {True: "activé", False: "désactivé", None: "introuvable"}
        lignes = []
        for name in self.lister_protocoles():
            filaire, wifi = self.recuperer_cases(name, f"{name}_WIRELESS").values()
            lignes.append((self.recuperer_libelle(name), etats[filaire], etats[wifi]))
        return lignes

    def analyser_donnees(self):
        print("\n--- Analyse des données de la page ---")
        nom = self.recuperer_nom()
        if nom:
            print(f"✅ Nom de l'imprimante : {nom}")
        else:
            print("❌ Nom de l'imprimante introuvable dans le HTML.")

        for libelle, filaire, wifi in self.recuperer_protocoles():
            print(f"{libelle} : {filaire} | Wi-Fi : {wifi}")

        return nom
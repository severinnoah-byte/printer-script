import re
from bs4 import BeautifulSoup


class ImprimanteScraper:
    def __init__(self, html_content):
        self.html_content = html_content
        self.soup = BeautifulSoup(html_content, "html.parser")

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

    def analyser_donnees(self):
        print("\n--- Analyse des données de la page ---")
        nom = self.recuperer_nom()
        if nom:
            print(f"✅ Nom de l'imprimante : {nom}")
        else:
            print("❌ Nom de l'imprimante introuvable dans le HTML.")
        return nom
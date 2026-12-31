from log import ImprimanteConnexion
from scrapper import ImprimanteScraper


def scanner(ip, utilisateur, mot_de_passe):
    """Se connecte à l'imprimante et renvoie (nom, lignes des protocoles)."""
    connexion = ImprimanteConnexion(ip, utilisateur, mot_de_passe)
    try:
        html = connexion.se_connecter_et_recuperer_html("/administration/setup/General")
        if html is None:
            raise RuntimeError("Connexion impossible. Vérifiez l'adresse IP et les identifiants.")

        scraper = ImprimanteScraper(html, connexion.driver)
        return scraper.recuperer_nom() or "introuvable", scraper.recuperer_protocoles()
    finally:
        connexion.fermer()
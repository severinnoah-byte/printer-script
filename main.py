from log import ImprimanteConnexion
from scrapper import ImprimanteScraper

if __name__ == "__main__":
    ip_address = input("Sur quelle imprimante voulez-vous vous connecter ? ")

    connexion = ImprimanteConnexion(ip_address)
    html_recupere = connexion.se_connecter_et_recuperer_html("/administration/setup/General")

    print("DEBUG html_recupere is None ? :", html_recupere is None)
    if html_recupere is not None:
        print("DEBUG longueur HTML :", len(html_recupere))
        scraper = ImprimanteScraper(html_recupere, connexion.driver)
        scraper.analyser_donnees()

    else:
        print("Impossible de récupérer le contenu de la page.")
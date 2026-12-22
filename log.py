import getpass
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ImprimanteConnexion:
    def __init__(self, ip_address):
        self.ip_address = ip_address
        self.url_base = f"http://{ip_address}"

        print("\n--- Authentification TopAccess ---")
        self.username = input("Entrez votre nom d'utilisateur : ")
        self.password = getpass.getpass("Entrez votre mot de passe : ")

    def se_connecter_et_recuperer_html(self, chemin_page="/administration/setup/General"):
        print(f"\nConnexion à l'imprimante {self.ip_address} via Selenium...")

        options = Options()
        # options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--ignore-certificate-errors")
        options.set_capability("pageLoadStrategy", "eager")

        driver = None
        try:
            driver = webdriver.Chrome(options=options)
            driver.set_page_load_timeout(20)
            wait = WebDriverWait(driver, 15)

            # 1. Page de connexion
            driver.get(self.url_base)

            # 2. Remplissage et validation
            champ_user = wait.until(EC.presence_of_element_located((By.ID, "username")))
            champ_pass = driver.find_element(By.ID, "password")

            champ_user.clear()
            champ_user.send_keys(self.username)
            champ_pass.clear()
            champ_pass.send_keys(self.password)

            bouton_valider = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[type="submit"], input[type="submit"]'))
            )
            bouton_valider.click()

            # Attendre que la session soit active
            wait.until(lambda d: "#/login" not in d.current_url)

            # 3. Navigation SPA vers la page protégée
            chemin_propre = chemin_page.lstrip("/")
            if chemin_propre.startswith("#/"):
                chemin_hash = chemin_propre
            elif chemin_propre.startswith("#"):
                chemin_hash = f"/{chemin_propre.lstrip('#')}"
            else:
                chemin_hash = f"#/{chemin_propre}"

            url_cible = f"{self.url_base}/{chemin_hash}"
            print(f"Navigation vers la page protégée : {url_cible}")
            driver.execute_script("window.location.hash = arguments[0];", chemin_hash)

            wait.until(lambda d: "#/login" not in d.current_url)
            wait.until(EC.presence_of_element_located((By.TAG_NAME, "ul")))
            return driver.page_source

        except Exception as e:
            print(f"Erreur lors de la connexion ou de la récupération : {e}")
            return None

        finally:
            if driver is not None:
                try:
                    driver.quit()
                except Exception:
                    pass
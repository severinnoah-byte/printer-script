import random
import sys
import threading
import tkinter as tk
import tkinter.font as tkfont
from pathlib import Path
from tkinter import messagebox, ttk


VERT = "#14532d"
ROUGE = "#b91c1c"
CREME = "#fffaf0"
OR = "#facc15"


class Application(tk.Tk):
    def __init__(self, scanner):
        super().__init__()
        self.scanner = scanner  # fonction fournie par main.py
        self.title("Scanner d'imprimante")

        # Icône de la fenêtre (icone.ico à côté de gui.py, ou incluse dans le .exe)
        dossier = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
        icone = dossier / "icone.ico"
        if icone.exists():
            self.iconbitmap(default=str(icone))

        self.geometry("300x220")  # taille de la fenêtre de connexion
        self.resizable(False, False)

        self.occupe = False
        self.identifiants = None  # mémorisés après la connexion

        self.appliquer_theme_noel()

        cadre = ttk.Frame(self, padding=6)
        cadre.pack(fill="both", expand=True)
        cadre.columnconfigure(1, weight=1)
        cadre.rowconfigure(5, weight=1)

        # Partie connexion : toujours visible
        champs = []
        self.widgets_login = []
        for ligne, texte in enumerate(("Adresse IP", "Utilisateur", "Mot de passe")):
            etiquette = ttk.Label(cadre, text=texte)
            etiquette.grid(row=ligne, column=0, sticky="w", pady=1)
            champ = ttk.Entry(cadre, width=16, show="*" if texte == "Mot de passe" else "")
            champ.grid(row=ligne, column=1, columnspan=2, sticky="ew", padx=(6, 0), pady=1)
            champs.append(champ)
            if ligne > 0:  # utilisateur et mot de passe : masqués après connexion
                self.widgets_login += [etiquette, champ]
        self.champ_ip, self.champ_utilisateur, self.champ_mdp = champs

        self.bouton = ttk.Button(cadre, text="Se connecter", command=self.lancer)
        self.bouton.grid(row=3, column=0, columnspan=3, pady=4)
        self.statut = ttk.Label(cadre)
        self.statut.grid(row=4, column=0, columnspan=3, sticky="w", pady=(0, 6))

        # Partie résultats : cachée tant que la connexion n'a pas réussi
        self.tableau = tk.Text(cadre, width=1, height=1, tabs=("180p", "270p"),
                               wrap="none", state="disabled", font="TkDefaultFont",
                               bg=CREME, fg="black")
        self.tableau.grid(row=5, column=0, columnspan=2, sticky="nsew")
        self.barre = ttk.Scrollbar(cadre, orient="vertical", command=self.tableau.yview)
        self.barre.grid(row=5, column=2, sticky="ns")
        self.tableau.config(yscrollcommand=self.barre.set)
        self.tableau.grid_remove()
        self.barre.grid_remove()

        self.police_titre = tkfont.nametofont("TkDefaultFont").copy()
        self.police_titre.configure(weight="bold")
        self.tableau.tag_configure("titre", font=self.police_titre)
        self.tableau.tag_configure("activé", foreground="blue")
        self.tableau.tag_configure("désactivé", foreground="red")
        self.tableau.tag_configure("introuvable", foreground="gray")

        self.bind("<Return>", lambda e: self.lancer())

    def appliquer_theme_noel(self):
        self.configure(bg=VERT)
        style = ttk.Style(self)
        style.theme_use("clam")  # ce thème accepte les couleurs personnalisées
        style.configure("TFrame", background=VERT)
        style.configure("TLabel", background=VERT, foreground="white")
        style.configure("TEntry", fieldbackground=CREME)
        style.configure("TButton", background=ROUGE, foreground="white", bordercolor=OR)
        style.map("TButton", background=[("disabled", "#7f1d1d"), ("active", "#dc2626")])

        # Bandeau avec la neige qui tombe
        self.bandeau = tk.Canvas(self, height=36, bg=ROUGE, highlightthickness=0)
        self.bandeau.pack(fill="x")
        self.flocons = [
            self.bandeau.create_text(random.randint(0, 500), random.randint(0, 36),
                                     text="❄", fill="white", font=("Segoe UI Symbol", random.randint(6, 10)))
            for _ in range(30)
        ]
        self.titre_noel = self.bandeau.create_text(150, 18, text="★ Joyeux Noël ★", fill=OR,
                                                   font=("Segoe UI", 12, "bold"))
        self.animer_neige()

    def animer_neige(self):
        for flocon in self.flocons:
            self.bandeau.move(flocon, 0, 1)
            x, y = self.bandeau.coords(flocon)
            if y > 40:  # le flocon repart du haut
                self.bandeau.coords(flocon, random.randint(0, 500), -5)
        # Le titre reste centré quand la fenêtre change de taille
        self.bandeau.coords(self.titre_noel, self.bandeau.winfo_width() / 2, 18)
        self.after(80, self.animer_neige)

    def lancer(self):
        if self.occupe:
            return
        ip = self.champ_ip.get().strip()
        if self.identifiants:
            utilisateur, mot_de_passe = self.identifiants
        else:
            utilisateur, mot_de_passe = self.champ_utilisateur.get().strip(), self.champ_mdp.get()
        if not ip or not utilisateur:
            messagebox.showwarning("Champs manquants", "Renseignez l'adresse IP et l'utilisateur.")
            return

        self.occupe = True
        self.bouton.config(state="disabled")
        self.statut.config(text="Connexion en cours...")
        self.afficher([])
        self.resultat = None
        self.saisie = (utilisateur, mot_de_passe)

        # Le scan tourne à part pour que la fenêtre ne se fige pas
        self.tache = threading.Thread(target=self.travail, args=(ip, utilisateur, mot_de_passe))
        self.tache.start()
        self.after(200, self.verifier)

    def travail(self, ip, utilisateur, mot_de_passe):
        try:
            self.resultat = self.scanner(ip, utilisateur, mot_de_passe)
        except Exception as e:
            self.resultat = e

    def verifier(self):
        if self.tache.is_alive():
            self.after(200, self.verifier)
            return

        self.occupe = False
        self.bouton.config(state="normal")
        if isinstance(self.resultat, Exception):
            self.statut.config(text="Échec")
            messagebox.showerror("Erreur", str(self.resultat))
            return

        # Connexion réussie : on mémorise les identifiants et on masque le login
        self.identifiants = self.saisie
        for widget in self.widgets_login:
            widget.grid_remove()
        self.champ_mdp.delete(0, "end")

        nom, lignes = self.resultat
        self.statut.config(text=f"Imprimante : {nom}")
        self.bouton.grid_remove()  # ensuite, Entrée suffit pour scanner
        self.geometry("500x500")  # la fenêtre s'agrandit pour les résultats
        self.tableau.grid()
        self.barre.grid()
        self.afficher(lignes)

    def afficher(self, lignes):
        self.tableau.config(state="normal")
        self.tableau.delete("1.0", "end")
        if lignes:
            self.tableau.insert("end", "Protocole\tFilaire\tWi-Fi\n", "titre")
        for libelle, filaire, wifi in lignes:
            self.tableau.insert("end", f"{libelle}\t")
            self.tableau.insert("end", filaire, filaire)
            self.tableau.insert("end", "\t")
            self.tableau.insert("end", wifi, wifi)
            self.tableau.insert("end", "\n")
        self.tableau.config(state="disabled")
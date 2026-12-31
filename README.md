# printer-script

*Le travail de Romain !*

Le script doit :

- [x] Les logs
- [x] Vérifier le nom de l'imprimante
- [x] Vérifier si les paramètres non nécessaires sont activés (si oui, les afficher)
- [ ] Paramètres réseau

Le script doit retourner les protocoles actifs et non actifs demandés.

> **ATTENTION**<br>
> Problème : si une page TopAccess est ouverte, le script risque de dysfonctionner.

## Notice d'utilisation

1. Commence par télécharger Python sur ta machine. Une fois ces étapes effectuées, il te faudra installer le projet en téléchargeant l'archive au format ZIP.
![Image 1, GitHub](img/Img-1.png)

2. Une fois le ZIP extrait, ouvre le dossier puis le sous-dossier `dist` : tu y trouveras les fichiers `.exe`, que tu pourras déplacer sur ton bureau si besoin.
![Image 2, Explorateur de fichiers](img/Img-2.png)

Avect le temps que j'avais j'ai pu faire 2 version du projet une version consol et une version avec un afichage graphique. scan-imprimante-console s'utilise avec la console et scan-printer avec l'interface graphique. A toi de choisir se qui te convient le mieux ! 

3. Choisis la version qui te convient le mieux :
   - **Version console** (`scan-imprimante-console`) : une fois la console lancée, suis les étapes indiquées. On te demandera d'abord l'adresse IP de l'imprimante, puis de t'y connecter.
     ![Image 3, Terminal](img/Img-3.png)
   - **Version application** (`scan-printer`) : une fois l'application lancée, suis les étapes indiquées.
     ![Image 5, Terminal](img/Img-5.png)

4. Une fenêtre Chrome va s'ouvrir : ne panique pas, tout est normal (du moins, je l'espère). Il est possible que Chrome te dise qu'il ne prend pas en charge les connexions sécurisées, il suffit juste d'accéder au site. Si tu as saisi le bon nom d'utilisateur et le bon mot de passe, le script devrait se connecter à TopAccess et afficher tous les paramètres demandés (protocoles Bonjour, LLMNR, IPv6) ainsi que d'autres paramètres secondaires, comme convenu.


> **Dans une future mise à jour**
> 1. Rajouter les infos réseau qu'il me manque
<<<<<<< HEAD
> 2. Mettre en place une interface graphique 
=======
> 2. ~~Mettre en place une interface graphique  ~~
>>>>>>> 2000e48 (rendu de projet)

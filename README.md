# printer-script<br>
<br>
*Le travail de Romain !* <br>
<br>
Le script doit :
- [x] Les logs<br>
- [x] Vérifier le nom de l'imprimante<br>
- [x] Vérifier si les paramètres non nécessaires sont activés (si oui, les afficher)<br>
- [ ] Paramètres réseau<br>
<br>
Le script doit retourner les protocoles actifs et non actifs demandés.
<br>
> **ATTENTION**<br>
> Problème : si une page TopAccess est ouverte, le script risque de dysfonctionner.
<br>
## Notice d'utilisation
<br>
1. Commence par télécharger Python sur ta machine. Une fois ces étapes effectuées, il te faudra installer le projet en téléchargeant l'archive au format ZIP.<br>
![Image 1, GitHub](img/Img-1.png)<br>
<br>
2. Une fois le ZIP extrait, ouvre le dossier puis le sous-dossier `dist` : tu y trouveras le fichier `.exe`, que tu pourras déplacer sur ton bureau si besoin.<br>
![Image 2, Explorateur de fichiers](img/Img-2.png)<br>
<br>
3. Une fois l'application lancée, il ne te reste plus qu'à suivre les étapes indiquées. On te demandera d'abord l'adresse IP de l'imprimante, puis de t'y connecter.<br>
![Image 3, Terminal](img/Img-3.png)<br>
<br>
4. Une fenêtre Chrome va s'ouvrir : ne panique pas, tout est normal (du moins, je l'espère). Si tu as saisi le bon mot de passe, le script devrait se connecter à TopAccess et afficher dans la console tous les paramètres demandés (protocole Bonjour, LLMNR, IPv6) ainsi que d'autres paramètres secondaires, comme convenu.<br>
![Image 4, Résultat](img/Img-4.png)
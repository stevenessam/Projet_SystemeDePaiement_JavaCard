 ## Project Smart Card - Security for IoT, CPS and Embedded Systems
 
 ### Groupe 9 - Master 2 Informatique IoT-CPS - 2024/2025
 - Grégory JEANNIN 
 - Eïdem ESSAFI 
 - Steven ESSAM

---

# Description du projet
Le projet SmartCard a été développé pour répondre à la nécessité de sécuriser les transactions et les communications en utilisant des cartes à puce. Les cartes à puce offrent un niveau de sécurité élevé grâce à leur capacité à stocker des informations sensibles et à effectuer des opérations cryptographiques. Ce projet vise à fournir une interface utilisateur pour interagir avec les cartes à puce et à implémenter des fonctionnalités de sécurité essentielles.

# Installation et Lancement du Projet

## Prérequis

### Java :
- Installer **JDK 8**.
- Ajouter le plugin **Ant** dans votre IDE (par exemple IntelliJ IDEA).

### Python :
- Assurez-vous que **Python 3.x** est installé sur votre machine.
- Installez les dépendances nécessaires via le fichier `requirements.txt`.

---

## Étapes d'installation

### Partie Java
1. Accédez au répertoire `java/`.
2. Exécutez le script de compilation et de téléversement (build and téléverse) pour envoyer le code sur la carte à puce.

### Partie Python
1. Accédez au répertoire `python/`.
2. Installez les dépendances :
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Lancez les différents modules Python selon les besoins :
   - **Démarrer le Serveur de Confiance :**
     ```bash
     python Server.py
     ```
   - **Simuler un Distributeur Automatique :**
     ```bash
     python VendingMachine.py Transaction.txt
     ```
   - **Tester toutes les fonctionnalités en mode Debug :**
     ```bash
     python debug.py
     ```

---

## Démarrage du Projet


### Étapes pour lancer le serveur

1. **Exécutez la commande suivante dans le terminal :**
   ```bash
   python .\Server.py
   ```

2. **Fonctionnement du serveur :**
   - Crée un serveur socket pour écouter les connexions.
   - Reçoit une connexion d’un distributeur.
   - Vérifie et sélectionne l’applet envoyé par le distributeur.
   - Envoie la clé publique et l’IP du serveur de la banque à la carte.
   - Reçoit une liste de transactions, la signe, puis renvoie la liste signée.


---

### Étapes pour lancer et utiliser `VendingMachine.py`

1. **Accéder au répertoire du projet :**
   - Ouvrez un terminal et naviguez vers le dossier `python/`.

2. **Lancer le script :**
   ```bash
   python .\VendingMachine.py .\Transaction.txt
   ```

3. **Entrer le code PIN :**
   - Lorsque le programme vous le demande, entrez :
     ```
     1234
     ```

4. **Vérification et finalisation :**
   - Le programme signera et vérifiera la transaction.
   - Une fois vérifiée, vous verrez le message suivant :
     ```
     Transaction vérifiée avec succès !!
     ```
   - La connexion sera ensuite fermée automatiquement.



## Liste d'instructions python du mode DEBUG
| Numéro | Description | Doit être connecté | Info demandé à l'utilisateur |
|----------|:-------------:|:-------------:|:-------------:|
| 0 | Ferme le programme | Non | Aucune |
| 1 | Se connecte à la carte | Non | Code PIN |
| 2 | Modifie le code PIN | Oui | Code PIN |
| 3 | Déconnexion de la carte | Oui | Aucune |
| 4 | Affiche le code PIN | Oui | Aucune |
| 5 | Affiche le nombre de tentatives restantes pour se connecter (3 maximum) | Non | Aucune |
| 6 | Signe un fichier | Oui | Fichier à signer |
| 7 | Récupère la clé publique | Oui | Aucune |
| 8 | Vérifie la signature du fichier entre le fichier de base et sa version déchiffrée (grâce à la clé publique de la carte) | Oui | Fichier signé |
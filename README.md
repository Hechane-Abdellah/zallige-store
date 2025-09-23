# Zellige Store

**Zellige Store** est une application web Django pour gérer un magasin en ligne de zelliges et produits artisanaux.  
Elle permet de naviguer, commander et gérer les produits facilement.

---

## 🔹 Fonctionnalités

- Affichage des produits avec images et détails
- Gestion des commandes et historique des commandes
- Gestion des utilisateurs : inscription, connexion, profil, mot de passe
- Interface d’administration pour gérer produits et commandes
- Upload de médias pour les produits

---

## 🔹 Prérequis

Avant de commencer, assurez-vous d’avoir installé :

- **Python 3.10 ou supérieur** : [https://www.python.org/downloads/](https://www.python.org/downloads/)  
- **Git** : [https://git-scm.com/downloads](https://git-scm.com/downloads)

---

## 🔹 Installation locale

1. **Cloner le projet depuis GitHub**

```bash
git clone https://github.com/Hechane-Abdellah/zellige_store.git
cd zellige_store
Créer un environnement virtuel

bash
Copy code
python -m venv venv
Activer l'environnement virtuel

Windows :

bash
Copy code
venv\Scripts\activate
Mac / Linux :

bash
Copy code
source venv/bin/activate
Installer les dépendances

bash
Copy code
pip install -r requirements.txt
Appliquer les migrations Django

bash
Copy code
python manage.py migrate
Créer un superutilisateur (optionnel)

bash
Copy code
python manage.py createsuperuser
Lancer le serveur local

bash
Copy code
python manage.py runserver
Ouvrez votre navigateur : http://127.0.0.1:8000/

🔹 Organisation du projet
php
Copy code
zellige_store/
├── accounts/        # Gestion des utilisateurs
├── orders/          # Gestion des commandes
├── products/        # Gestion des produits et templates
├── static/          # Fichiers CSS, JS et images statiques
├── media/           # Images des produits et uploads utilisateurs
├── zellige_store/    # Configuration Django
├── requirements.txt # Liste des dépendances Python
└── manage.py        # Script de gestion Django
🔹 Notes importantes
Le fichier .gitignore ignore les fichiers temporaires et la base de données locale (db.sqlite3)

Le dossier media/ contient les images des produits, assurez-vous qu’il soit présent

Pour mettre à jour le projet depuis GitHub :

bash
Copy code
git pull
Pour sauvegarder vos modifications locales sur GitHub :

bash
Copy code
git add .
git commit -m "Message décrivant les modifications"
git push
🔹 Contributions
Les contributions sont les bienvenues !

Forkez le projet

Créez une branche pour votre fonctionnalité (git checkout -b feature/NomFeature)

Commitez vos changements (git commit -m "Ajouter une fonctionnalité")

Poussez votre branche (git push origin feature/NomFeature)

Ouvrez un Pull Request

🔹 Contact
Pour toute question ou support :
Abdellah Hechane

GitHub : https://github.com/Hechane-Abdellah

Email : à compléter si nécessaire

🔹 Licence
Ce projet est sous licence MIT. Voir le fichier LICENSE pour plus de détails.

yaml
Copy code

---

✅ Ce README est **complet et prêt pour GitHub** :  

- Instructions claires pour **installer et exécuter le projet**  
- Explications sur la **structure du projet**  
- Notes importantes pour les fichiers à ignorer  
- Sections pour **contributions et contact**  

---

Si tu veux, je peux te faire **une version encore plus visuelle** avec des **images, captures d’écran et icônes** pour que ce README soit attractif pour les clients ou utilisateurs finaux.  

Veux‑tu que je fasse ça ?







Ask ChatGPT

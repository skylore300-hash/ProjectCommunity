# Projet Communautaire - Alertes et Bons Plans Locaux

## 1. Contexte
Dans notre communauté, nous avons besoin d'un canal rapide et fiable pour partager des informations importantes :
- alertes de sécurité,
- opportunités locales (stages, emplois),
- evenements,
- services utiles.

Ce projet propose une application web simple, accessible et evolutive pour centraliser ces informations.

## 2. Objectif
Permettre aux membres de la communauté de :
1. Publier des alertes ou informations utiles.
2. Consulter les messages recents.
3. Filtrer les informations par categorie.
4. (Optionnel) Interagir via likes/commentaires.

## 3. Fonctionnalites principales
1. Publication de messages
- Titre
- Description
- Categorie (securite, job, evenement, services...)
- Localisation (optionnelle)

2. Consultation des messages
- Liste des alertes recentes
- Tri/filtre par categorie

3. Interaction minimale (optionnel)
- Likes
- Commentaires

## 4. Technologies
- Frontend : HTML, CSS, JavaScript
- Backend : Python + Flask
- Base de donnees : SQLite

Pourquoi ce choix :
- Flask est rapide a mettre en place.
- SQLite est leger et ideal pour un projet local/communautaire.
- Stack simple pour faciliter la contribution de nouveaux membres.

## 5. Structure des dossiers

```text
ProjectCommunity/
|-- app.py
|-- requirements.txt
|-- .gitignore
|-- README.md
|-- instance/
|   `-- .gitkeep
|-- static/
|   |-- css/
|   |   `-- style.css
|   `-- js/
|       `-- app.js
`-- templates/
    `-- index.html
```

## 6. Initialisation du projet (Windows PowerShell)

### 6.1 Pre-requis
- Python 3.10+
- Git

### 6.2 Cloner le depot
```powershell
git clone <url-du-repo>
cd ProjectCommunity
```

### 6.3 Creer et activer un environnement virtuel
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 6.4 Installer les dependances
```powershell
pip install -r requirements.txt
```

### 6.5 Lancer l'application
```powershell
python app.py
```

Application disponible sur :
- http://127.0.0.1:5000

## 7. Workflow Git et creation des branches

### 7.1 Branches recommandees
- `main` : version stable en production
- `develop` : integration continue des nouvelles fonctionnalites
- `feature/*` : nouvelles fonctionnalites
- `fix/*` : corrections de bugs
- `hotfix/*` : correction urgente depuis `main`

### 7.2 Initialiser les branches principales
```powershell
git checkout -b develop
git push -u origin develop
```

### 7.3 Creer une branche de fonctionnalite
```powershell
git checkout develop
git pull origin develop
git checkout -b feature/publication-alertes
```

### 7.4 Commit et push
```powershell
git add .
git commit -m "feat: ajout publication des alertes"
git push -u origin feature/publication-alertes
```

### 7.5 Ouvrir une Pull Request
- Source : `feature/publication-alertes`
- Cible : `develop`
- Validation par revue de code

## 8. Evolutions possibles
- Carte interactive des alertes
- Notifications email/SMS
- Moderation intelligente et filtres automatiques
- Tableau de bord admin

## 9. Benefices pour la communaute
- Diffusion rapide d'informations critiques
- Meilleure visibilite des opportunites locales
- Renforcement de la cohesion communautaire

## 10. Contribution
1. Creer une branche depuis `develop`.
2. Coder une fonctionnalite ciblee.
3. Ajouter des tests si necessaire.
4. Ouvrir une Pull Request claire et documentee.

---
Projet simple, concret et evolutif pour une communication locale plus efficace.

# 📁 File Manager Automation - Gestionnaire de fichiers intelligent

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-En_développement-yellow?style=for-the-badge)

**Automatisation intelligente de l'organisation de fichiers**

[Installation](#-installation) • [Utilisation](#-utilisation) • [Roadmap](#-roadmap) • [Documentation](#-documentation)

</div>

---

## 📋 Table des matières

- [Vue d'ensemble](#-vue-densemble)
- [Fonctionnalités](#-fonctionnalités)
- [Installation](#-installation)
- [Utilisation](#-utilisation)
- [Structure du projet](#-structure-du-projet)
- [Configuration](#%EF%B8%8F-configuration)
- [Roadmap](#-roadmap)
- [Contribuer](#-contribuer)
- [Auteur](#-auteur)

---

## 🔍 Vue d'ensemble

**File Manager Automation** est un projet Python d'automatisation de gestion de fichiers. Développé progressivement avec une approche **step-by-step**, ce projet évolue d'un simple script d'organisation vers un système intelligent utilisant l'IA pour classifier et organiser automatiquement vos fichiers.

### 🎯 Objectifs du projet

- ✅ Apprendre Python de manière pratique
- ✅ Comprendre la manipulation de fichiers
- ✅ Découvrir l'architecture logicielle
- ✅ Progresser vers l'IA et le Machine Learning
- ✅ Créer un outil utile au quotidien

---

## ⚡ Fonctionnalités

### Version 1.0 (Actuelle) ✅

- [x] **Organisation par type** : Classe automatiquement les fichiers par extension
- [x] **Catégories prédéfinies** : Images, Documents, Vidéos, Audio, Archives
- [x] **Gestion de base** : Déplacement sécurisé des fichiers
- [x] **Feedback utilisateur** : Affichage du résultat dans la console

### Catégories supportées

| Catégorie | Extensions |
|-----------|-----------|
| **Images** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg` |
| **Documents** | `.pdf`, `.doc`, `.docx`, `.txt`, `.odt` |
| **Vidéos** | `.mp4`, `.avi`, `.mkv`, `.mov`, `.flv` |
| **Audio** | `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg` |
| **Archives** | `.zip`, `.rar`, `.7z`, `.tar`, `.gz` |

---

## 📦 Installation

### Prérequis

- Python 3.6 ou supérieur
- Aucune dépendance externe (utilise uniquement la bibliothèque standard Python)

### Étapes d'installation

1. **Cloner le repository**

```bash
git clone https://github.com/must4ph4/FileManagerAutomation.git
cd FileManagerAutomation
```

2. **Vérifier la version Python**

```bash
python --version
# Doit afficher Python 3.6+
```

3. **Installer les dépendances** (actuellement aucune)

```bash
pip install -r requirements.txt
```

4. **C'est prêt !**

```bash
python main.py
```

---

## 🎮 Utilisation

### Utilisation basique (V1.0)

```bash
# Lancer le script
python main.py
```

Le script organise automatiquement les fichiers de votre dossier **Téléchargements** (Downloads).

### Fonctionnement

```
Avant :
📂 Downloads/
├── photo.jpg
├── document.pdf
├── video.mp4
├── chanson.mp3
└── archive.zip

Après :
📂 Downloads/
├── 📂 images/
│   └── photo.jpg
├── 📂 documents/
│   └── document.pdf
├── 📂 videos/
│   └── video.mp4
├── 📂 audio/
│   └── chanson.mp3
└── 📂 archives/
    └── archive.zip
```

### Exemple de sortie console

```
✓ photo.jpg → images/
✓ document.pdf → documents/
✓ video.mp4 → videos/
✓ chanson.mp3 → audio/
✓ archive.zip → archives/

Organisation terminée !
```

---


## 📂 Structure du projet

### Version 1.0 (Simple)

```
FileManagerAutomation/
│
├── main.py              # Script principal
├── requirements.txt     # Dépendances (vide pour l'instant)
├── README.md           # Ce fichier
└── .gitignore          # Fichiers à ignorer par Git
```

### Structure future (à venir)

```
FileManagerAutomation/
│
├── config/
│   ├── __init__.py
│   ├── settings.py          # Configuration
│   └── categories.json      # Définitions catégories
│
├── core/
│   ├── __init__.py
│   ├── scanner.py           # Scan de fichiers
│   ├── classifier.py        # Classification
│   ├── organizer.py         # Organisation
│   └── duplicates.py        # Gestion doublons
│
├── utils/
│   ├── __init__.py
│   ├── logger.py           # Système de logs
│   └── helpers.py          # Fonctions utilitaires
│
├── main.py                 # Point d'entrée
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuration

### Modifier le dossier cible

Par défaut, le script cible le dossier **Downloads**. Pour changer :

```python
# Dans main.py, ligne 8
test = Path.home() / 'Downloads'  # ← Modifier ici

# Exemples :
test = Path.home() / 'Desktop'           # Bureau
test = Path.home() / 'Documents'         # Documents
test = Path('./mon_dossier')             # Dossier personnalisé
```

### Ajouter des catégories

```python
# Dans main.py, lignes 10-16
categories = {
    'images': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'},
    'documents': {'.pdf', '.doc', '.docx', '.txt', '.odt'},
    'videos': {'.mp4', '.avi', '.mkv', '.mov', '.flv'},
    'audio': {'.mp3', '.wav', '.flac', '.aac', '.ogg'},
    'archives': {'.zip', '.rar', '.7z', '.tar', '.gz'},
    
    # Ajouter vos catégories ici :
    'code': {'.py', '.js', '.cpp', '.h', '.java'},
    'tableurs': {'.xlsx', '.xls', '.csv', '.ods'},
}
```

---

## 🗺️ Roadmap

### ✅ Version 1.0 - Les bases (ACTUELLE)
- [x] Organisation simple par extension
- [x] Catégories prédéfinies
- [x] Dossier Downloads ciblé

### 🔄 Version 1.1 - Améliorations (Prochaine)
- [ ] Gestion des doublons (renommage automatique)
- [ ] Gestion des erreurs (permissions, fichiers en cours d'utilisation)
- [ ] Statistiques (nombre de fichiers déplacés, taille totale)
- [ ] Confirmation avant exécution
- [ ] Mode simulation (voir ce qui serait fait sans vraiment déplacer)

### 🚀 Version 1.5 - Flexibilité
- [ ] Fichier de configuration externe (JSON/YAML)
- [ ] Organisation par date (Année/Mois)
- [ ] Organisation par taille (Petits/Moyens/Grands)
- [ ] Ignorer les fichiers système
- [ ] Logging dans un fichier
- [ ] Interface en ligne de commande (arguments)

### 🤖 Version 2.0 - Intelligence
- [ ] Analyse du nom de fichier (mots-clés)
- [ ] Extraction de texte (PDF, DOCX)
- [ ] Classification par contenu
- [ ] Détection automatique de catégories
- [ ] Suggestions intelligentes

### 🧠 Version 3.0 - IA avancée
- [ ] Machine Learning (classification sémantique)
- [ ] Reconnaissance d'images (contenu des photos)
- [ ] OCR sur images scannées
- [ ] Apprentissage des préférences utilisateur
- [ ] Prédiction des catégories

### 🌐 Version 4.0 - Automatisation totale
- [ ] Surveillance temps réel (watchdog)
- [ ] Planification automatique (chaque jour à 10h)
- [ ] Interface graphique (GUI)
- [ ] API REST
- [ ] Application web/mobile

---

## 📚 Documentation

### Concepts utilisés (V1.0)

#### 1. Module `pathlib`
Manipulation moderne de chemins et fichiers en Python.

```python
from pathlib import Path

# Obtenir le dossier utilisateur
home = Path.home()  # /Users/ton_nom/

# Joindre des chemins
downloads = home / 'Downloads'

# Vérifier existence
if downloads.exists():
    print("Le dossier existe")

# Lister les fichiers
for fichier in downloads.iterdir():
    print(fichier.name)
```

#### 2. Module `shutil`
Opérations de haut niveau sur les fichiers.

```python
import shutil

# Déplacer un fichier
shutil.move('source.txt', 'destination/source.txt')
```

#### 3. Dictionnaires Python
Stocker les catégories et leurs extensions.

```python
categories = {
    'images': {'.jpg', '.png'},  # Clé: valeur (set)
    'documents': {'.pdf', '.doc'}
}

# Accéder
print(categories['images'])  # {'.jpg', '.png'}
```

#### 4. Boucles et conditions
Parcourir et filtrer les fichiers.

```python
for fichier in dossier.iterdir():
    if fichier.is_file():  # Seulement les fichiers
        if fichier.suffix == '.jpg':  # Extension
            print("C'est une image")
```

### Ressources pour apprendre

- 📖 [Documentation Python officielle](https://docs.python.org/fr/3/)
- 📖 [pathlib - Tutoriel](https://docs.python.org/3/library/pathlib.html)
- 📺 [Video : Manipulation de fichiers en Python](https://www.youtube.com/)
- 📝 [Real Python - Working with Files](https://realpython.com/working-with-files-in-python/)

---

## 🐛 Problèmes connus (V1.0)

### ⚠️ Limitations actuelles

1. **Pas de gestion des doublons**
   - Si un fichier existe déjà, le script peut planter
   - **Solution V1.1** : Renommage automatique

2. **Pas de gestion d'erreurs**
   - Fichiers en cours d'utilisation
   - Permissions refusées
   - **Solution V1.1** : Try/except

3. **Pas de confirmation**
   - Le script s'exécute immédiatement
   - **Solution V1.1** : Demander confirmation

4. **Fichiers inconnus ignorés**
   - Extensions non reconnues ne sont pas déplacées
   - **Solution V1.1** : Dossier "Autres"

---

## 🤝 Contribuer

Ce projet est un **projet d'apprentissage personnel**, mais les suggestions sont les bienvenues !

### Comment aider

1. 🐛 Signaler un bug → [Ouvrir une issue](https://github.com/must4ph4/FileManagerAutomation/issues)
2. 💡 Proposer une fonctionnalité
3. 📖 Améliorer la documentation
4. ⭐ Mettre une étoile si le projet vous plaît

---

## 📝 Changelog

### [1.0.0] - 2026-02-03

#### Ajouté
- Organisation basique par type de fichier
- Support de 5 catégories principales
- README complet
- Structure de base du projet

---

## 📄 Licence

Ce projet est sous licence **MIT** - voir le fichier [LICENSE](LICENSE) pour plus de détails.

---

## 👤 Auteur

**must4ph4 F4sk4**

- 🐙 GitHub: [@must4ph4](https://github.com/must4ph4)
- 📧 Email: faska.mustapha@lpogustaveeiffel59.net
- 💼 Portfolio: [En construction]

---

## 🎓 Apprentissage

Ce projet fait partie de mon portfolio d'apprentissage en :
- 🐍 Python
- 🤖 Intelligence Artificielle
- 🔐 Cybersécurité
- ⚙️ Automatisation

### Objectifs pédagogiques

```python
learning_goals = {
    "Python": ["Manipulation fichiers", "POO", "Bonnes pratiques"],
    "IA": ["Classification", "NLP", "ML"],
    "DevOps": ["Git", "CI/CD", "Tests"],
    "Soft_Skills": ["Documentation", "Progression", "Persévérance"]
}
```

---

## 💡 Inspiration

> *"La meilleure façon d'apprendre à programmer, c'est de programmer."*

Ce projet est construit **étape par étape** pour comprendre chaque ligne de code avant d'avancer. Pas de copier-coller, uniquement de la compréhension.

---

## 🙏 Remerciements

- 🐍 La communauté Python pour les excellentes ressources
- 📚 Real Python pour les tutoriels
- 🤖 Claude AI pour l'assistance pédagogique
- ☕ Le café, pour rester concentré

---

<div align="center">

### 📈 Progression du projet

![Progress](https://progress-bar.dev/15/?title=Vers_l'IA&width=300)

**Version actuelle : 1.0 → Objectif final : 4.0**

---

**⭐ N'oubliez pas de mettre une étoile si ce projet vous aide !**

Made with ❤️ and curiosity by must4ph4

*"Un voyage de mille lieues commence toujours par un premier pas."* - Lao Tseu

</div>

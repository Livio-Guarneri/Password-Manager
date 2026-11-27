# 🔐 Password Manager V2.1

Gestionnaire de mots de passe développé en Python dans le terminal.

Ce projet permet de stocker, gérer et consulter des mots de passe tout en protégeant l'accès à l'application grâce à un mot de passe maître.

---

## Fonctionnalités

### Gestion des mots de passe

✅ Ajouter un mot de passe

✅ Modifier automatiquement un mot de passe existant

✅ Afficher tous les mots de passe

✅ Afficher le mot de passe d'une application spécifique

✅ Supprimer un mot de passe

✅ Supprimer tous les mots de passe

✅ Renommer une application

✅ Afficher le nombre total d'applications enregistrées

✅ Tri alphabétique des applications lors de l'affichage

---

### Sécurité

✅ Mot de passe maître

✅ Création automatique du mot de passe maître lors du premier lancement

✅ Confirmation du mot de passe maître

✅ Vérification du mot de passe au démarrage

✅ Maximum de 3 tentatives de connexion

✅ Gestion des fichiers de configuration invalides ou corrompus

---

### Outils intégrés

✅ Générateur de mots de passe sécurisés

✅ Analyse de robustesse des mots de passe

✅ Sauvegarde automatique des données

✅ Chargement automatique des données au démarrage

---

## Technologies utilisées

- Python 3
- JSON
- pathlib
- secrets
- string

---

## Installation

Cloner le dépôt :

```bash
git clone https://github.com/VOTRE-PSEUDO/password-manager.git
cd password-manager
```

Lancer l'application :

```bash
python main.py
```

---

## Structure du projet

```text
password-manager/
│
├── main.py
├── README.md
├── .gitignore
├── données.json
└── master.json
```

Les fichiers `données.json` et `master.json` sont ignorés par Git afin d'éviter la publication de données personnelles ou sensibles.

---

## Fonctionnement

### Premier lancement

L'application créera automatiquement un mot de passe maître :

```text
Créer votre mot de passe maître :
Confirmez votre mot de passe maître :
```

Après validation, le mot de passe maître sera enregistré et utilisé lors des lancements futurs.

### Lancements suivants

L'utilisateur doit fournir le mot de passe maître :

```text
Entrée le mot de passe :
```

Trois erreurs successives entraînent le refus d'accès.

---

## Gestion des erreurs

Le programme gère notamment :

- Les entrées vides
- Les types de données incorrects
- Les fichiers JSON absents
- Les fichiers JSON vides
- Les fichiers JSON corrompus
- Les doublons d'applications

---

## Version actuelle

### V1

- Gestion complète des mots de passe
- Sauvegarde JSON
- Générateur de mots de passe
- Analyse de robustesse

### V2.1

- Introduction du mot de passe maître
- Limitation du nombre de tentatives
- Sécurisation de l'accès à l'application

---

## Améliorations prévues

### V2.2

- Hashage du mot de passe maître (SHA-256)

### V2.3

- Chiffrement des mots de passe enregistrés

### V3

- Masquage des mots de passe à l'affichage
- Export de données
- Interface graphique

---

## Auteur

Livio Guarneri

Projet personnel réalisé dans le cadre de l'apprentissage de Python.
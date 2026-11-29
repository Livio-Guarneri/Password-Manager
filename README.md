# 🔐 Password Manager V2.2

Gestionnaire de mots de passe développé en Python dans le terminal.

Le programme permet de stocker et gérer des mots de passe tout en protégeant l'accès grâce à un mot de passe maître sécurisé par hashage SHA-256.

---

# Fonctionnalités

## Gestion des mots de passe

✅ Ajouter un mot de passe

✅ Modifier automatiquement un mot de passe existant

✅ Afficher tous les mots de passe

✅ Afficher le mot de passe d'une application

✅ Supprimer un mot de passe

✅ Supprimer tous les mots de passe

✅ Renommer une application

✅ Afficher le nombre total d'applications

✅ Tri alphabétique lors de l'affichage

---

## Sécurité

✅ Mot de passe maître

✅ Création automatique du mot de passe maître lors du premier lancement

✅ Confirmation du mot de passe maître

✅ Vérification du mot de passe au démarrage

✅ Limitation à 3 tentatives de connexion

✅ Détection des fichiers de configuration invalides

✅ Gestion des fichiers corrompus

✅ Hashage SHA-256 du mot de passe maître

---

## Outils intégrés

✅ Générateur de mots de passe sécurisés

✅ Analyse de robustesse des mots de passe

✅ Sauvegarde automatique des données

✅ Chargement automatique des données

---

# Technologies utilisées

- Python 3
- JSON
- pathlib
- hashlib
- secrets
- string

---

# Installation

Cloner le dépôt :

```bash
git clone https://github.com/Livio-Guarneri/Password-Manager.git
cd Password-Manager
```

Lancer l'application :

```bash
python password.py
```

---

# Structure du projet

```text
Password-Manager/
│
├── password.py
├── README.md
└── .gitignore
```

---

# Fonctionnement

## Premier lancement

Si aucun mot de passe maître n'existe :

```text
Créer votre mot de passe maître :
Confirmez votre mot de passe maître :
```

Le mot de passe est ensuite hashé avec SHA-256 avant d'être stocké.

---

## Lancements suivants

Le programme demande :

```text
Entrée le mot de passe :
```

Le mot de passe saisi est hashé puis comparé au hash enregistré.

Après 3 tentatives incorrectes :

```text
Accès refusé
```

---

# Gestion des erreurs

Le programme gère :

- Les entrées vides
- Les applications en double
- Les fichiers JSON absents
- Les fichiers JSON vides
- Les fichiers JSON corrompus
- Les mots de passe incorrects
- Les conflits de noms lors du renommage

---

# Système de score des mots de passe

Le score est calculé à partir :

- de la longueur
- de la présence de minuscules
- de la présence de majuscules
- de la présence de chiffres
- de la présence de caractères spéciaux
- du nombre de catégories utilisées

Classification :

```text
0 - 19   : Très faible
20 - 39  : Faible
40 - 59  : Moyen
60 - 79  : Fort
80 - 100 : Très fort
```

---

# Versions

## V1

- Gestion complète des mots de passe
- Sauvegarde JSON
- Générateur de mots de passe
- Score de robustesse

## V2.1

- Mot de passe maître
- Limitation à 3 tentatives

## V2.2

- Hashage SHA-256 du mot de passe maître
- Stockage sécurisé du hash au lieu du mot de passe en clair

---

# Améliorations prévues

## V2.3

- Chiffrement des mots de passe enregistrés

## V3

- Masquage des mots de passe à l'affichage
- Export des données
- Interface graphique

---

# Auteur

Livio Guarneri

Projet personnel réalisé dans le cadre de l'apprentissage de Python.
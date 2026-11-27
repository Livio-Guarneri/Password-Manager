# Password Manager V1

Gestionnaire de mots de passe développé en Python dans le terminal.

## Fonctionnalités

- Ajouter un mot de passe
- Modifier automatiquement un mot de passe existant
- Afficher tous les mots de passe
- Afficher le mot de passe d'une application
- Supprimer un mot de passe
- Supprimer tous les mots de passe
- Générer un mot de passe sécurisé
- Évaluer la robustesse d'un mot de passe
- Renommer une application
- Afficher le nombre total d'applications enregistrées
- Tri alphabétique lors de l'affichage
- Sauvegarde automatique au format JSON

## Technologies utilisées

- Python 3
- JSON
- pathlib
- secrets
- string

## Installation

Cloner le dépôt :

```bash
git clone https://github.com/TON-PSEUDO/password-manager.git
cd password-manager
```

Lancer le programme :

```bash
python main.py
```

## Structure du projet

```text
password-manager/
│
├── main.py
├── README.md
└── .gitignore
```

## Fonctionnalités de sécurité

- Utilisation de `secrets` pour la génération des mots de passe.
- Vérification de la robustesse des mots de passe.
- Validation des entrées utilisateur.
- Gestion insensible à la casse pour les noms d'applications.

## Axes d'amélioration prévus

### Version 2

- Mot de passe maître
- Chiffrement des données stockées
- Protection contre plusieurs tentatives incorrectes

## Auteur

Livio Guarneri
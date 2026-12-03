# 🔐 Password Generator

## 📌 Présentation du projet

Ce projet réalisé en Python permet de vérifier la validité d'un mot de passe, de le hacher et de l'enregistrer dans un fichier JSON.

L'objectif est également d'éviter l'enregistrement de mots de passe identiques.

## 🔗 Lien du projet

Le code source du projet est disponible sur GitHub :

[Password Generator](https://github.com/camilla-dabrowskigoual/password_generator)

## ⚙️ Fonctionnalités

- Saisie d'un mot de passe par l'utilisateur.
- Vérification des critères de sécurité.
- Affichage des critères manquants si le mot de passe est invalide.
- Hachage du mot de passe avec l'algorithme SHA-256.
- Stockage des mots de passe hachés dans un fichier JSON.
- Comparaison des mots de passe pour éviter les doublons.
- Conservation des anciens mots de passe enregistrés.

## 🔒 Critères de validation

Le mot de passe doit contenir au minimum :

- 8 caractères ;
- une lettre majuscule ;
- une lettre minuscule ;
- un chiffre ;
- un caractère spécial parmi `!@#$%^&*`.

## 🛠️ Technologies utilisées

- **Python** : langage de programmation.
- **Hashlib** : bibliothèque permettant de hacher les mots de passe avec SHA-256.
- **JSON** : bibliothèque permettant de lire et d'enregistrer les données.
- **Visual Studio Code** : environnement de développement.
- **Git et GitHub** : gestion des versions du projet.

## 📂 Structure du projet

- `password.py` : programme principal.
- `all_passwords.json` : fichier contenant les mots de passe hachés.
- `README.md` : documentation du projet.

## 🚀 Utilisation

1. Cloner le dépôt GitHub.
2. Ouvrir le dossier du projet dans Visual Studio Code.
3. Vérifier que le fichier `all_passwords.json` existe et contient une liste JSON valide (`[]` si aucun mot de passe n'est enregistré).
4. Exécuter le programme avec la commande `python password.py`.
5. Saisir un mot de passe et suivre les instructions affichées dans le terminal.

## 🎯 Objectifs pédagogiques

Ce projet permet de mettre en pratique différentes notions de Python :

- Les variables.
- Les conditions `if` et `else`.
- Les boucles `while`.
- Les fonctions.
- Les listes et la méthode `append()`.
- L'utilisation de bibliothèques.
- La lecture et l'écriture dans un fichier JSON.
- Le hachage de données.

## ⚠️ Sécurité

Ce projet est réalisé dans un cadre pédagogique. Le hachage SHA-256 seul n'est pas recommandé pour le stockage de véritables mots de passe. Il est donc conseillé d'utiliser uniquement des mots de passe fictifs.

## 👩‍💻 Auteur

Camilla Dabrowski-Goual

 TP 1 — Maîtriser les Classes et Objets en Python



##  Présentation du TP

Ce dépôt contient les travaux pratiques réalisés dans le cadre du **TP 1 : Maîtriser les Classes et Objets en Python**.

L'objectif principal est de mettre en pratique les concepts fondamentaux de la **Programmation Orientée Objet (POO)** en Python, à travers plusieurs exercices permettant de concevoir des classes, de créer des objets et de manipuler leurs attributs et méthodes.

Les exercices permettent également de découvrir des mécanismes avancés du langage Python, notamment les attributs de classe, les propriétés et les méthodes spéciales.

##  Objectifs pédagogiques

- Comprendre la notion de classe et d'objet.
- Définir des attributs et des méthodes.
- Utiliser le constructeur `__init__()`.
- Distinguer les attributs de classe des attributs d'instance.
- Comprendre et utiliser le décorateur `@property`.
- Manipuler des listes contenant des objets.
- Implémenter des méthodes de recherche.
- Utiliser les méthodes spéciales telles que `__repr__()` et `__len__()`.
- Organiser un programme Python en plusieurs modules.

## 📚 Contenu du TP

### Exercice 1 — Compteur de visites de pages

**Objectif :** Distinguer les attributs de classe et les attributs d'instance.

Création de la classe `CompteurPage` permettant de simuler le comptage des visites de différentes pages web.

**Notions abordées :**
- Attributs de classe.
- Attributs d'instance.
- Constructeur `__init__()`.
- Méthodes d'instance.
- Gestion d'un compteur global partagé.

### Exercice 2 — Carnet d'adresses

**Objectif :** Travailler avec des listes d'objets, des propriétés et des mécanismes de recherche.

Création de deux classes :

- `Contact` : représente un contact avec son nom, son numéro de téléphone et son adresse e-mail.
- `Carnet` : permet de gérer une collection de contacts et d'effectuer des recherches.

**Notions abordées :**
- Décorateur `@property`.
- Méthode `__repr__()`.
- Méthode spéciale `__len__()`.
- Listes d'objets.
- Compréhension de liste (*List Comprehension*).
- Recherche partielle et insensible à la casse.

##  Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3 | Langage de programmation |
| Visual Studio Code | Environnement de développement |
| Git | Gestion de versions |
| GitHub | Hébergement du projet |

##  Structure du projet

```text
TP-1-Ma-tr-iser-les-Classes-et-Objets-en-Python/
│
├── Exercice-1/
│   └── compteur_page.py
│
├── Exercice-2/
│   ├── contact.py
│   └── carnet.py
│
├── main.py
│
└── README.md
```

*L'arborescence est indicative et peut être adaptée à l'organisation réelle des fichiers du dépôt.*

## Installation et exécution

### 1. Cloner le dépôt

```bash
git clone https://github.com/haytamjoundi1/TP-1-Ma-tr-iser-les-Classes-et-Objets-en-Python.git
```

### 2. Accéder au dossier

```bash
cd TP-1-Ma-tr-iser-les-Classes-et-Objets-en-Python
```

### 3. Vérifier l'installation de Python

```bash
python3 --version
```

### 4. Exécuter les exercices

Selon l'organisation des fichiers :

```bash
python3 main.py
```

Ou exécuter directement un exercice :

```bash
python3 Exercice-1/compteur_page.py
```

## Compétences acquises

À travers ce TP, les compétences suivantes sont développées :

- Conception et implémentation de classes Python.
- Création et manipulation d'instances.
- Gestion des données partagées entre plusieurs objets.
- Utilisation des propriétés pour contrôler l'accès aux informations.
- Manipulation de collections d'objets.
- Recherche et filtrage de données.
- Utilisation des méthodes spéciales de Python.
- Modularisation et organisation du code.

## Auteur

**Haytam JOUNDI**
---

*Ce dépôt est réalisé dans un cadre pédagogique afin de renforcer les connaissances en programmation orientée objet avec Python.*

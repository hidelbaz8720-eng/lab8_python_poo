# TP 8 : Gestion de contexte avancée en Python

## Informations générales

- **Module :** Programmation Orientée Objet (POO)
- **Langage :** Python
- **Plateforme :** MLIAEdu
- **TP :** 8 – Gestion de contexte avancée


---

## Objectifs du TP

Ce TP a pour objectif de maîtriser les gestionnaires de contexte en Python et leur utilisation pour gérer automatiquement les ressources.

Les notions étudiées :

- Les méthodes magiques `__enter__()` et `__exit__()`.
- Le mot-clé `with`.
- Le décorateur `@contextmanager`.
- L'instruction `yield`.
- Le bloc `try / finally`.
- Le module `contextlib`.
- La classe `ExitStack`.
- La gestion des exceptions.
- La lecture et l'écriture des fichiers.
- La journalisation avec `datetime`.
- La lecture des fichiers CSV avec `csv`.

---

# Exercice 1 : Gestion manuelle et avancée des contextes

## Objectif

Créer et utiliser différents gestionnaires de contexte pour gérer automatiquement les fichiers et plusieurs ressources.


### Résultats obtenus

- Création et suppression automatique du fichier temporaire.
- Fermeture automatique des ressources.
- Gestion simultanée de plusieurs fichiers avec `ExitStack`.

---
<img width="1920" height="1080" alt="ex1" src="https://github.com/user-attachments/assets/a096b5a9-3c89-406d-8672-76097ccea848" />

# Exercice 2 : Gestion de connexion et journalisation

## Objectif

Développer un système capable de gérer une connexion simulée à un service et d'enregistrer automatiquement les événements dans un fichier journal.


### Résultats obtenus

- Simulation de connexion et déconnexion.
- Journalisation automatique des opérations.
- Gestion de plusieurs ressources avec `ExitStack`.
- Fermeture des ressources même en cas d'exception.
- Compréhension du mécanisme LIFO (Last In, First Out).

---
<img width="1920" height="1080" alt="ex2" src="https://github.com/user-attachments/assets/df78ea10-aca2-4c24-9df1-20d67fa37f62" />

# Exercice 3 : BatchProcessor

## Objectif

Créer un gestionnaire de contexte nommé `BatchProcessor` capable de lire un fichier CSV, traiter plusieurs opérations et enregistrer les événements dans un journal.

### Organisation des fichiers

```text
exercice3/
│
├── exercice3.py
├── operations.csv
└── journal.log
```

### Fichier operations.csv

```csv
operation
calculer_total
convertir_texte
verifier_donnees
generer_rapport
```

### Classe BatchProcessor

La classe utilise :

- `__enter__()` pour ouvrir les fichiers.
- `process()` pour traiter les opérations.
- `log()` pour enregistrer les événements.
- `close_resources()` pour fermer les ressources.
- `__exit__()` pour garantir le nettoyage automatique.



### Résultats obtenus

- Lecture des opérations à partir d'un fichier CSV.
- Transformation des opérations en majuscules.
- Enregistrement des débuts et fins de traitement.
- Génération automatique de `journal.log`.
- Gestion des erreurs de lecture et d'écriture.
- Fermeture des fichiers même en cas d'exception.

---
<img width="1920" height="1080" alt="ex3" src="https://github.com/user-attachments/assets/4cacae0d-0b36-41a3-9c37-9166f406fe70" />

# Bilan général du TP

| Exercice | Notions principales |
|---|---|
| Exercice 1 | `__enter__`, `__exit__`, `@contextmanager`, `yield`, `ExitStack` |
| Exercice 2 | Gestion des connexions, journalisation, exceptions, `ExitStack` |
| Exercice 3 | Gestionnaire personnalisé, CSV, logs, traitement batch, exceptions |

## Compétences acquises

À la fin de ce TP, je suis capable de :

- Créer mes propres gestionnaires de contexte.
- Utiliser les méthodes magiques `__enter__()` et `__exit__()`.
- Comprendre le fonctionnement de `with`.
- Créer un gestionnaire avec `@contextmanager`.
- Utiliser `ExitStack` pour gérer plusieurs ressources.
- Gérer les exceptions pendant l'utilisation des ressources.
- Lire et traiter des fichiers CSV.
- Automatiser la journalisation avec `datetime`.
- Garantir la fermeture des fichiers après un traitement.

---

## Technologies utilisées

- Python 3
- `contextlib`
- `datetime`
- `csv`
- `pathlib` (Exercices 1 et 3)

Aucune bibliothèque externe n'est nécessaire.

---

## Conclusion

Ce TP m'a permis d'approfondir la gestion de contexte en Python et de comprendre l'importance du nettoyage automatique des ressources.

J'ai appris à développer des gestionnaires de contexte personnalisés, à composer plusieurs ressources avec `ExitStack` et à gérer les erreurs de manière fiable.

Ces notions sont particulièrement utiles dans les applications professionnelles qui manipulent des fichiers, des connexions à des bases de données et des ressources externes.

**TP 8 terminé – 100% de progression sur MLIAEdu.**

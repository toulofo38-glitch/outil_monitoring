# System Monitor - Outil de Monitoring et Reporting Automatisé

## 📋 Description

Outil léger de supervision système développé en Python pour surveiller l'état des machines (CPU, RAM, disque), détecter les anomalies de performance et générer des rapports automatisés.

## 🎯 Objectifs

- Surveiller l'utilisation du CPU, de la RAM et du disque
- Détecter les anomalies de performance
- Générer des rapports exploitables
- Automatiser certaines tâches de maintenance
- Alerter en cas de dépassement de seuils critiques

## 📁 Architecture du Projet
system_monitor/
│
├── main.py # Point d'entrée et orchestration
├── monitor.py # Collecte des données système
├── reporter.py # Génération des rapports
├── utils.py # Fonctions utilitaires et seuils
└── README.md # Documentation

## 📋 Prérequis

- **Système d'exploitation** : Windows 10/11 ou Linux
- **Python** : Version 3.6 ou supérieure
- **Bibliothèques** : Aucune installation requise (utilise les modules standards)

## 🚀 Installation

1. **Cloner ou copier le projet** dans un dossier de votre choix

2. **Ouvrir un terminal** dans le dossier `system_monitor`

3. **Lancer le script principal** :

   python main.py

Le programme va :

1- Collecter les données système toutes les 60 secondes
2- Afficher les statistiques en temps réel dans la console
3- Générer un rapport dans system_report.txt
4- Alerter si des seuils critiques sont dépassés
5- Proposer un nettoyage automatique du disque si nécessaire

Arrêt du programme

Appuyez sur Ctrl + C pour arrêter le monitoring.

⚙️ Fonctionnalités

Collecte des données

CPU : Pourcentage d'utilisation
RAM : Mémoire utilisée
Disque : Espace utilisé sur le disque principal

Analyse des données

Détection automatique des anomalies :

Surcharge CPU
RAM saturée
Disque plein

Génération de rapports

Création d'un fichier system_report.txt contenant :

La date et l'heure du rapport
Les statistiques système
Le statut (normal/critique) de chaque composant
Des recommandations personnalisées

Nettoyage automatique

Lorsque l'espace disque est critique (>95%), le script propose de nettoyer le dossier temporaire.
# 🚀 Pipeline DevOps–MLOps pour Modèle de Machine Learning

[![CI/CD Pipeline](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-blue)](https://github.com)
[![Docker](https://img.shields.io/badge/Docker-Ready-brightgreen)](https://www.docker.com/)
[![AWS](https://img.shields.io/badge/AWS-EC2-orange)](https://aws.amazon.com/)
[![Python](https://img.shields.io/badge/Python-3.9-blue)](https://www.python.org/)

## 📚 Table des Matières

- [Introduction](#introduction)
- [Objectifs Pédagogiques](#objectifs-pédagogiques)
- [Architecture](#architecture)
- [Technologies Utilisées](#technologies-utilisées)
- [Structure du Projet](#structure-du-projet)
- [Guide d'Installation](#guide-dinstallation)
- [Étapes du Projet](#étapes-du-projet)
- [Déploiement](#déploiement)
- [Tests](#tests)
- [Contributeurs](#contributeurs)

## 🎯 Introduction

Ce projet combine **DevOps** et **MLOps** pour créer un pipeline complet de déploiement d'un modèle de Machine Learning. Les étudiants apprendront à :

- Entraîner un modèle ML sur AWS
- Créer une API REST avec Flask
- Conteneuriser l'application avec Docker
- Automatiser le déploiement avec GitHub Actions
- Déployer sur AWS EC2

## 🎓 Objectifs Pédagogiques

### DevOps
- ✅ Gestion de version avec Git/GitHub
- ✅ Conteneurisation avec Docker
- ✅ CI/CD avec GitHub Actions
- ✅ Déploiement cloud sur AWS EC2

### MLOps
- ✅ Préparation et nettoyage de données
- ✅ Entraînement de modèle ML
- ✅ Sérialisation de modèle (pickle/joblib)
- ✅ Exposition via API REST
- ✅ Monitoring et versioning de modèle

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   GitHub    │─────▶│GitHub Actions│─────▶│   AWS EC2   │
│  Repository │      │   (CI/CD)    │      │   Docker    │
└─────────────┘      └──────────────┘      └─────────────┘
                                                    │
                                                    ▼
                                            ┌─────────────┐
                                            │  Flask API  │
                                            │   + Model   │
                                            └─────────────┘
```

### Flux de Travail

1. **Développement** : Code poussé sur GitHub
2. **CI/CD** : GitHub Actions build et test automatiquement
3. **Conteneurisation** : Docker image créée
4. **Déploiement** : Image déployée sur EC2
5. **Production** : API accessible publiquement

## 🛠️ Technologies Utilisées

| Catégorie | Technologie | Usage |
|-----------|------------|-------|
| **ML** | Scikit-learn | Entraînement du modèle |
| **API** | Flask | Exposition du modèle |
| **Conteneurisation** | Docker | Packaging de l'application |
| **CI/CD** | GitHub Actions | Automatisation |
| **Cloud** | AWS EC2 | Hébergement |
| **Notebook** | Jupyter/SageMaker | Expérimentation ML |

## 📁 Structure du Projet

```
devops-mlops-aws-project/
├── README.md                    # Documentation principale
├── requirements.txt             # Dépendances Python
├── notebooks/
│   └── train_model.ipynb       # Notebook d'entraînement
├── model/
│   └── model.pkl               # Modèle sérialisé
├── api/
│   ├── app.py                  # Application Flask
│   ├── model_loader.py         # Chargement du modèle
│   └── __init__.py
├── docker/
│   └── Dockerfile              # Configuration Docker
├── tests/
│   └── test_api.py             # Tests unitaires
├── .github/
│   └── workflows/
│       └── ci.yml              # Pipeline CI/CD
└── docs/
    ├── architecture.png        # Schéma d'architecture
    └── screenshots/            # Captures d'écran
```

## 🚀 Guide d'Installation

### Prérequis

- Python 3.9+
- Docker Desktop
- Compte AWS (Learner Lab)
- Git installé
- Compte GitHub


## 📖 Étapes du Projet

### Étape A : Création du Notebook AWS

**Objectif** : Configurer l'environnement d'entraînement ML

1. Se connecter à AWS Learner Lab
2. Créer une instance SageMaker Notebook ou Cloud9
3. Uploader le notebook `train_model.ipynb`


### Étape B : Entraînement du Modèle ML

**Objectif** : Entraîner un modèle de classification


### Étape C : Sauvegarde du Modèle

**Objectif** : Sérialiser le modèle pour le déploiement


### Étape D : Création de l'API Flask

**Objectif** : Exposer le modèle via endpoints REST


### Étape E : Dockerfile

**Objectif** : Conteneuriser l'application


### Étape F : Build & Run Docker

### Étape G : Repository GitHub

**Objectif** : Versionner le code

### Étape H : GitHub Actions (CI/CD)

**Objectif** : Automatiser le build et les tests

### Étape I : Déploiement AWS EC2

**Objectif** : Déployer en production

**Étapes** :

1. **Créer une instance EC2**

2. **Se connecter à l'instance**

3. **Installer Docker**

4. **Déployer l'application**

5. **Tester**

##  Tests

### Tests Locaux

### Tests avec Postman

**Test 1 : Health Check**

**Test 2 : Prédiction**


## 📝 Livrables

### 1. Rapport PDF

Le rapport doit contenir :

**PARTIE 1 : Contexte & Architecture**
- Description du projet
- Schéma d'architecture
- Explication pipeline DevOps
- Explication pipeline MLOps

**PARTIE 2 : Étapes Réalisées**
- Toutes les captures d'écran listées ci-dessus
- Explications détaillées pour chaque étape
- Code snippets pertinents

### 2. Repository GitHub

Contenant tout le code source et la documentation.

## 👥 Contributeurs

- **Nom Étudiant 1** - INSSAF BENZEKRI
- **Nom Étudiant 2** - ADAM RADDAOUI


**🎓 Projet Tutoré - DevOps & MLOps**  
*Année Universitaire 2025-2026*

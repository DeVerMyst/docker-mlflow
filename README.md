# Infrastructure de Tracking MLOps avec MLflow et FastAPI

Ce code met en place un environnement de tracking complet pour le Machine Learning. Il comprend une API FastAPI capable d'enregistrer des métriques et des paramètres dans un serveur MLflow centralisé, le tout orchestré par Docker Compose.

## Structure du Projet

```plaintext
mlflow-docker\
├── docker-compose.yml        # Orchestration de l'API et de MLflow
├── mlflow_data/              # Volume local persistant (Base SQLite et Artefacts)
└── app/                      # Micro-service client API
    ├── main.py               # Script FastAPI avec intégration mlflow
    ├── Dockerfile            # Build basé sur python-slim et uv
    ├── pyproject.toml        # Dépendances (fastapi, mlflow, uvicorn)
    └── uv.lock               # Verrouillage des versions

```

## Architecture des Services

1. **MLflow Server** : Accessible sur le port 5000. Il utilise SQLite comme base de données backend pour stocker les métadonnées des expériences et le système de fichiers local pour les artefacts (modèles, graphiques).
2. **FastAPI Client** : Accessible sur le port 8000. Il communique avec MLflow via le réseau interne Docker en utilisant l'URI `http://mlflow:5000`.

## Configuration de la Persistance

La persistance des données est garantie par un volume nommé lié au dossier `mlflow_data`. Ce dossier contient :

* `mlflow.db` : La base SQLite contenant l'historique des runs, paramètres et métriques.
* `artifacts/` : Le stockage des fichiers lourds (modèles exportés, fichiers logs).

## Lancement des services

Démarrez l'infrastructure en mode détaché :

```bash
docker-compose up -d --build

```

## Utilisation de l'API

Pour générer des données de test dans MLflow, appelez le point de terminaison suivant plusieurs fois :

```bash
# Via navigateur ou terminal
curl http://localhost:8000/enregistrer_valeur

```

Chaque appel génère un nouveau "Run" dans l'expérience nommée "Experience_Demo".

## Consultation des résultats

Accédez à l'interface graphique de MLflow pour visualiser les courbes et comparer les runs :

**URL :** [http://localhost:5000](https://www.google.com/search?q=http://localhost:5000)
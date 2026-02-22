import os
import random

import mlflow
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Configuration MLflow via variable d'environnement
MLFLOW_URI = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
mlflow.set_tracking_uri(MLFLOW_URI)

@app.get('/')
async def root():
    return {"status": "API is running", "tracking_uri": MLFLOW_URI}

@app.get('/enregistrer_valeur')
async def enregistrer_valeur():
    try:
        # On définit une expérience par défaut
        mlflow.set_experiment("Experience_Demo")
        
        with mlflow.start_run() as run:
            valeur = random.random()
            # Log de paramètre et de métrique
            mlflow.log_param("type_donnee", "aleatoire")
            mlflow.log_metric("score_aleatoire", valeur)
            
            return {
                "message": "Valeur enregistrée", 
                "valeur": valeur,
                "run_id": run.info.run_id
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
import joblib
import os
import logging

logger = logging.getLogger(__name__)

def load_model(model_name="model.pkl"):
    try:
        PROJECT_ROOT = r"C:\Users\Benzekri\Desktop\devops-mlops-aws-project"
        model_path = os.path.join(PROJECT_ROOT, "model", model_name)

        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found: {model_path}")

        model = joblib.load(model_path)
        logger.info(f" Modèle chargé : {model_path}")
        return model

    except Exception as e:
        logger.error(f" Erreur chargement modèle : {e}")
        raise

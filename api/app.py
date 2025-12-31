from flask import Flask, request, jsonify
import joblib
import numpy as np
import os
import logging

# Configuration
app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../model/model.pkl")

IRIS_LABELS = ['setosa', 'versicolor', 'virginica']
N_FEATURES = 4  # Iris dataset

# Logging (important en prod)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)

# Chargement du modèle
try:
    model = joblib.load(MODEL_PATH)
    logger.info(" Modèle chargé avec succès")
except Exception as e:
    logger.error(f" Erreur chargement modèle : {e}")
    model = None


# Routes
@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None
    }), 200


@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    # Lire le JSON
    data = request.get_json()
    if not data or "features" not in data:
        return jsonify({"error": "Missing 'features' in request"}), 400

    features = data["features"]

    try:
        # Si ton modèle attend un array 2D
        prediction = model.predict([features])
        return jsonify({"prediction": prediction.tolist()})
    except Exception as e:
        return jsonify({"error": str(e)}), 500



@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "message": "Iris ML API is running succesfully.",
        "endpoints": {
            "health": "/health",
            "predict": "/predict"
        }
    })
    

# Lancement de l'application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

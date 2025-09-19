import os
print('CWD:', os.getcwd())
from flask import Flask, request, jsonify
import pickle
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

from flask import render_template

# Chargement des modèles au démarrage
MODELS = {}

def load_models():
    model_files = {
        "salary": "salary_model.pkl",
        "resume_screen": "resume_screen_model.pkl",
        "job_fit": "job_fit_model.pkl",
        "candidate_priority": "candidate_priority_model.pkl"
    }
    for key, filename in model_files.items():
        path = os.path.join("models", filename)
        with open(path, "rb") as f:
            MODELS[key] = pickle.load(f)

load_models()

# Fonction générique de préparation des données
def prepare_input(data):
    # Exemple générique : transformer en DataFrame
    # À adapter selon le modèle
    if isinstance(data, dict):
        return pd.DataFrame([data])
    elif isinstance(data, list):
        return pd.DataFrame(data)
    else:
        raise ValueError("Format d'entrée non supporté")

@app.route("/api/salary/predict", methods=["POST"])
def predict_salary():
    try:
        input_data = request.get_json()
        X = prepare_input(input_data)
        model = MODELS["salary"]
        prediction = model.predict(X)
        return jsonify({"prediction": prediction.tolist()})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/resume_screen/predict", methods=["POST"])
def predict_resume_screen():
    try:
        input_data = request.get_json()
        X = prepare_input(input_data)
        model = MODELS["resume_screen"]
        prediction = model.predict(X)
        return jsonify({"prediction": prediction.tolist()})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/job_fit/predict", methods=["POST"])
def predict_job_fit():
    try:
        input_data = request.get_json()
        X = prepare_input(input_data)
        model = MODELS["job_fit"]
        prediction = model.predict(X)
        return jsonify({"prediction": prediction.tolist()})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/candidate_priority/predict", methods=["POST"])
def predict_candidate_priority():
    try:
        input_data = request.get_json()
        X = prepare_input(input_data)
        model = MODELS["candidate_priority"]
        prediction = model.predict(X)
        return jsonify({"prediction": prediction.tolist()})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# Helper to render the main interface with options
def render_api_interface(selected_model=None, lock_model=False):
    return render_template(
        "index.html",
        selected_model=selected_model,
        lock_model=lock_model
    )

# Root interface
@app.route("/")
def index():
    return render_api_interface()

# Dedicated API interfaces
@app.route("/resume_screen")
def resume_screen_interface():
    return render_api_interface(selected_model='resume_screen', lock_model=True)

@app.route("/candidate_priority")
def candidate_priority_interface():
    return render_api_interface(selected_model='candidate_priority', lock_model=True)

@app.route("/job_fit")
def job_fit_interface():
    return render_api_interface(selected_model='job_fit', lock_model=True)

@app.route("/salary")
def salary_interface():
    return render_api_interface(selected_model='salary', lock_model=True)

# Route générique pour tester les modèles via le formulaire UI
@app.route("/predict", methods=["POST"])
def predict():
    try:
        model_key = request.form.get("model")
        input_text = request.form.get("input")
        # Essayer de parser en JSON, sinon traiter comme texte brut
        import json
        try:
            input_data = json.loads(input_text)
        except Exception:
            input_data = {"text": input_text}
        X = prepare_input(input_data)
        model = MODELS[model_key]
        prediction = model.predict(X)
        result = prediction.tolist()
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"result": f"Erreur: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)

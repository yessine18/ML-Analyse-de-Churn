from flask import Flask, request, jsonify, render_template
import numpy as np
import pandas as pd
import pickle

import joblib

app = Flask(__name__)

# Charger le modèle Random Forest depuis le fichier .h5

with open("rfc.pkl", "rb") as f:
    rfc = pickle.load(f)
# Définir la route principale
@app.route('/')
def home():
    return render_template('index.html')

# Route pour prédire à partir d'une requête API
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Récupérer les données de la requête JSON
        data = request.get_json()

        # Vérifier que toutes les caractéristiques sont présentes
        features = ['CreditScore', 'Age', 'Balance', 'NumOfProducts', 'EstimatedSalary']
        if not all(feature in data for feature in features):
            return jsonify({"error": "Données incomplètes ! Veuillez fournir toutes les caractéristiques."}), 400

        # Convertir en array numpy pour la prédiction
        input_data = np.array([[data[feature] for feature in features]])

        # Prédiction
        prediction = rfc.predict(input_data)[0]

        # Envoyer la réponse JSON
        return jsonify({'prediction': int(prediction)})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Lancer l'application Flask
if __name__ == '__main__':
    app.run(debug=True)

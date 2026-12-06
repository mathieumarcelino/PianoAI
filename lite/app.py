from flask import Flask
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)  # Active CORS pour toutes les routes

# Charger les données depuis le fichier JSON
with open('results.json', 'r') as f:
    results = json.load(f)

@app.route('/music/g/<combination>/52/0.5', methods=['GET'])
def get_music_by_combination(combination):
    # Vérifier si la combinaison existe dans les résultats
    cleaned_combination = ' '.join(combination.split('_'))  # Convertir les underscores en espaces si nécessaire
    if cleaned_combination in results:
        return results[cleaned_combination]
    else:
        return 'Combination not found', 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)

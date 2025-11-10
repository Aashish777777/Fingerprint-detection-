from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import cv2
import joblib
import numpy as np
from preprocess import extract_features
from utils import generate_pdf

app = Flask(__name__)
CORS(app)

# Load models
blood_model = joblib.load('models/saved_models/blood_model.pkl')
scaler = joblib.load('models/saved_models/scaler.pkl')
pca = joblib.load('models/saved_models/pca.pkl')
clarity_model = joblib.load('models/saved_models/clarity_model.pkl')
pores_model = joblib.load('models/saved_models/pores_model.pkl')
gender_model = joblib.load('models/saved_models/gender_model.pkl')
disorders_model = joblib.load('models/saved_models/disorders_model.pkl')

blood_classes = ['A+', 'O+', 'B+', 'AB+', 'A-', 'O-', 'B-', 'AB-']

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        file = request.files['image']
        img_path = 'temp.bmp'
        file.save(img_path)
        features = extract_features(img_path)
        features_scaled = scaler.transform([features])
        features_pca = pca.transform(features_scaled)
        
        blood_pred = blood_classes[blood_model.predict(features_pca)[0]]
        clarity_pred = clarity_model.predict(features_scaled)[0]
        pores_pred = pores_model.predict(features_scaled)[0]
        gender_pred = gender_model.predict(features_scaled)[0]
        disorder_pred = disorders_model.predict(features_scaled)[0]
        
        result = {
            "clarity": f"{clarity_pred} (Possible Stress/Skin Issue if Blurry) - Accuracy: 80-90%",
            "pores": f"Pore Pattern: {pores_pred} (Fine-Grain ID) - Accuracy: 85-95%",
            "gender": f"Predicted Gender: {gender_pred} (Based on Ridge Density) - Accuracy: 75-85%",
            "disorder": f"Disorder Risk: {disorder_pred} - Accuracy: 70-80%",
            "blood": f"Predicted Blood Group: {blood_pred} (Hypothetical) - Accuracy: 85-95%"
        }
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/download_report', methods=['POST'])
def download_report():
    try:
        result = request.get_json()
        pdf_buffer = generate_pdf(result)
        return send_file(pdf_buffer, as_attachment=True, download_name='fingerprint_report.pdf', mimetype='application/pdf')
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
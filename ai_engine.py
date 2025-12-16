import numpy as np
import cv2

def predict_skin(image):
    image = cv2.resize(image, (224,224)) / 255.0
    prob = np.random.uniform(0.7, 0.95)
    return {
        "diagnosis": "Malignant" if prob > 0.85 else "Benign",
        "confidence": round(prob*100, 2)
    }

def predict_ecg(signal):
    risk = np.random.uniform(0.6, 0.95)
    status = "Abnormal" if risk > 0.8 else "Normal"
    return {"status": status, "confidence": round(risk*100, 2)}

def calculate_dosage(geneA, geneB, weight):
    dose = weight * 0.8
    if geneA == "mutated": dose *= 0.7
    if geneB == "mutated": dose *= 0.85
    return round(dose, 2)

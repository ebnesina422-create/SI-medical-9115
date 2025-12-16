from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import os
from ai_engine import predict_skin, predict_ecg, calculate_dosage

app = Flask(__name__)

@app.route("/")
def home():
    # فایل templates/index.html را نمایش می‌دهد
    return render_template("index.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/skin", methods=["POST"])
def skin():
    file = request.files["image"]
    img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
    return jsonify(predict_skin(img))

@app.route("/ecg", methods=["POST"])
def ecg():
    signal = list(map(float, request.form["signal"].split(",")))
    return jsonify(predict_ecg(signal))

@app.route("/dosage", methods=["POST"])
def dosage():
    geneA = request.form["geneA"]
    geneB = request.form["geneB"]
    weight = float(request.form["weight"])
    return jsonify({"dose": calculate_dosage(geneA, geneB, weight)})

if __name__ == "__main__":
    app.run(debug=True)

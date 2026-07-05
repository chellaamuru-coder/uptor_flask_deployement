from flask import Flask,request,jsonify
import pickle
import numpy as np
with open ("linear_model.pkl","rb") as f:
    model = pickle.load(f)

app= Flask(__name__)
@app.route("/",methods =["GET"])
def index():
    return jsonify({
        "message":"Welcome to linear Regression API"
    })

@app.route("/predict",methods = ["POST"])
def predict():
    data = request.get_json()
    if not data or "year" not in data:
        return jsonify({
            "error": "Please provide JSON body with"
        })



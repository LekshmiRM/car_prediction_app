from flask import Flask, request, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("car_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    Year = int(request.form["Year"])
    Present_Price = float(request.form["Present_Price"])
    Kms_Driven = int(request.form["Kms_Driven"])
    Fuel_Type = int(request.form["Fuel_Type"])
    Seller_Type = int(request.form["Seller_Type"])
    Transmission = int(request.form["Transmission"])
    Owner = int(request.form["Owner"])
   

    features = np.array([[Year,Present_Price, Kms_Driven,Fuel_Type,Seller_Type,Transmission,Owner]])
                           

    prediction = model.predict(features)[0]

    return render_template("index.html", prediction_text=f"Predicted Price: ₹ {prediction:.2f} lakh")

if __name__ == "__main__":
    app.run(debug=True)

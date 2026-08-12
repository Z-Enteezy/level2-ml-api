from flask import Flask, request, jsonify
import joblib

# Class definition required for unpickling
class SimpleLoanModel:
    def predict(self, credit_score, income):
        if credit_score >= 650 and income >= 35:
            return "Approved"
        return "Rejected"

app = Flask(__name__)
model = joblib.load("loan_model.pkl")

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Loan Prediction API is Live!"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    credit_score = data.get("credit_score", 0)
    income = data.get("income", 0)
    status = model.predict(credit_score, income)
    return jsonify({
        "credit_score": credit_score,
        "income": income,
        "status": status
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

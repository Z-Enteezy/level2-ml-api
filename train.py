import joblib

class SimpleLoanModel:
    def predict(self, credit_score, income):
        if credit_score >= 650 and income >= 35:
            return "Approved"
        return "Rejected"

print("Building light AI model...")
model = SimpleLoanModel()
joblib.dump(model, "loan_model.pkl")
print("Model saved as 'loan_model.pkl' successfully!")

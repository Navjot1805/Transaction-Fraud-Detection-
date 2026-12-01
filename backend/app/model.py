
from pathlib import Path
import joblib


# Locate the project root
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate the saved model
MODEL_PATH = BASE_DIR / "artifacts" / "fraud_model.pkl"


# Load model artifact
artifact = joblib.load(MODEL_PATH)

pipeline = artifact["pipeline"]
threshold = artifact["threshold"]


def predict_transaction(transaction_data):

    probability = pipeline.predict_proba(
        transaction_data
    )[0][1]

    prediction = int(probability >= threshold)

    return {
        "fraud_probability": round(float(probability), 4),
        "prediction": prediction,
        "result": "Fraud" if prediction == 1 else "Legitimate"
    }

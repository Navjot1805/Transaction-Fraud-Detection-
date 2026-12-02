
from fastapi import FastAPI

from app.schemas import TransactionInput
from app.model import predict_transaction
from app.utils import prepare_transaction


app = FastAPI(
    title="Transaction Fraud Detection API",
    description="ML-powered transaction fraud detection",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Fraud Detection API is running!"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": True
    }


@app.post("/predict")
def predict_fraud(transaction: TransactionInput):

    transaction_data = prepare_transaction(transaction)

    result = predict_transaction(transaction_data)

    return result

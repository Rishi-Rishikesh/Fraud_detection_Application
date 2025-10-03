from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
from datetime import datetime
import os
from typing import List, Optional

# Get the current directory
current_dir = os.path.dirname(os.path.abspath(__file__))
model_dir = os.path.join(current_dir, "model")

app = FastAPI(title="Fraud Detection API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and scaler
try:
    model_path = os.path.join(model_dir, "fraud_model.pkl")
    scaler_path = os.path.join(model_dir, "scaler.pkl")
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    print("Model and scaler loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    scaler = None

class TransactionRequest(BaseModel):
    transaction_amount: float
    account_balance: float
    risk_score: float
    is_weekend: bool
    transaction_time: str
    device_type: str
    location_match: bool

class TransactionResponse(BaseModel):
    prediction: int
    probability: float
    risk_level: str
    timestamp: str

@app.post("/predict", response_model=TransactionResponse)
async def predict_fraud(transaction: TransactionRequest):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        # Convert to DataFrame
        data = pd.DataFrame([transaction.dict()])
        
        # Preprocess
        data['device_type'] = data['device_type'].map({
            'Mobile': 0, 'Desktop': 1, 'Tablet': 2
        })
        data['is_weekend'] = data['is_weekend'].astype(int)
        data['location_match'] = data['location_match'].astype(int)
        
        # Scale features
        features = scaler.transform(data)
        
        # Make prediction
        prediction = int(model.predict(features)[0])
        probability = float(model.predict_proba(features)[0][1])
        
        risk_level = "High" if probability > 0.7 else "Medium" if probability > 0.3 else "Low"
        
        return TransactionResponse(
            prediction=prediction,
            probability=probability,
            risk_level=risk_level,
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
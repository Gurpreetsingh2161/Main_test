from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import xgboost as xgb
import pandas as pd
import pickle
import os

app = FastAPI(title="MaintAI Predictive Maintenance API")

# Add CORS middleware to allow requests from the Vercel frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (can be restricted to Vercel URL in production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "xgboost_model.pkl")
model = None

@app.on_event("startup")
def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        print("Model loaded successfully.")
    else:
        print(f"Warning: Model not found at {MODEL_PATH}")

class EngineData(BaseModel):
    # Depending on exact inputs, using a generic list or dictionary.
    # The frontend or user must pass the required features matching the model training.
    features: list

@app.post("/predict")
def predict(data: EngineData):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        # Assuming features are provided in the exact order required by the model
        df = pd.DataFrame([data.features])
        prediction = model.predict(df)
        return {"rul_prediction": float(prediction[0])}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": model is not None}

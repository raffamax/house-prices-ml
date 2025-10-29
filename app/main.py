import os
import joblib
import pandas as pd
from fastapi import FastAPI, Body, HTTPException
from app.schemas import HouseFeatures, PredictResponse
import re

ARTIFACT_PATH = os.getenv("MODEL_PATH", "artifacts/model.pkl")
app = FastAPI(title="House Prices API", version="1.0.0")

_bundle = joblib.load(ARTIFACT_PATH)
PIPE = _bundle["pipeline"]
NUM_COLS = _bundle.get("num_cols", [])
CAT_COLS = _bundle.get("cat_cols", [])
CANON = _bundle.get("canonicalized", False)

def canonical(col: str) -> str:
    return re.sub(r"[\s/\-]+", "", col.strip())

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictResponse)
def predict(
    payload: HouseFeatures = Body(
        ...,
        examples={
            "default": {
                "summary": "Exemplo mínimo",
                "value": {
                    "GrLivArea": 1500,
                    "OverallQual": 7,
                    "GarageCars": 2,
                    "GarageArea": 450,
                    "YearBuilt": 2005,
                    "Neighborhood": "NAmes",
                    "MSZoning": "RL",
                    "FullBath": 2
                }
            }
        },
    )
):
    try:
        d = payload.model_dump(by_alias=True, exclude_none=True)

        if CANON:
            d = {canonical(k): v for k, v in d.items()}

        cols = list(NUM_COLS) + list(CAT_COLS)
        row = {c: d.get(c, None) for c in cols}
        df = pd.DataFrame([row], columns=cols)

        pred = float(PIPE.predict(df)[0])
        return {"price": round(pred, 2)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Erro na predição: {e}")

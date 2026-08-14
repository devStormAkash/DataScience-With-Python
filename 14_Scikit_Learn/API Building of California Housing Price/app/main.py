from fastapi import FastAPI
from fastapi.responses import JSONResponse
from housing_schema import Housing,ResponseModel
import joblib 
import pandas as pd
from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "model.pkl")
pipeline = joblib.load(BASE_DIR / "pipeline.pkl")
app = FastAPI()

@app.get("/")
def health():
  return JSONResponse(status_code=200,
                      content={
                        "success":True,
                        "message":"I am healthy route"
                      })


@app.post("/predict",response_model=ResponseModel)
def predict_price(payload:Housing):
  payload = payload.model_dump()
  df = pd.DataFrame([payload])
  transformed = pipeline.transform(df)
  predicted_price = model.predict(transformed)

  return ResponseModel(
    median_house_value=float(predicted_price[0])
  )



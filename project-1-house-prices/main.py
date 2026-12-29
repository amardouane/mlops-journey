from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()
model = joblib.load("model.joblib")


class House(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float


@app.get("/")
def home():
    return {"message": "House price API is running"}


@app.post("/predict")
def predict(house: House):
    features = [[
        house.MedInc, house.HouseAge, house.AveRooms, house.AveBedrms,
        house.Population, house.AveOccup, house.Latitude, house.Longitude,
    ]]
    price = model.predict(features)[0]
    return {"predicted_price_usd": round(float(price) * 100000)}
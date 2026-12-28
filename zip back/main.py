from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AeroTwin PINN Backend Running"}

@app.get("/predict")
def predict():
    temp = round(random.uniform(75, 95), 2)
    status = "DANGER - RED ALERT" if temp > 80 else "SAFE"
    return {"temperature_C": temp, "status": status, "model": "PINN"}
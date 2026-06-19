"""
3D Traffic Simulation & Congestion Prediction API
---------------------------------------------------
Three endpoints power the whole frontend:

  GET /api/network         -> the real road network for a city (OpenStreetMap)
  GET /api/predict         -> ML-predicted speed/congestion for an hour of day
  GET /api/vehicles/state  -> current positions of simulated vehicles

Run with:  uvicorn main:app --reload
Docs at:   http://localhost:8000/docs  (FastAPI generates this automatically)
"""
import time

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.osm_network import get_city_network
from app.model.predictor import predict_speed
from app.simulate import get_vehicle_state

app = FastAPI(title="3D Traffic Simulation & Congestion Prediction API")

# Allow the Vite dev server (and any frontend) to call this API from the browser.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Downloading a city's road graph from OSM takes a few seconds, so cache it
# in memory per process rather than re-fetching on every request.
_network_cache: dict = {}


def _get_cached_network(city: str) -> dict:
    if city not in _network_cache:
        _network_cache[city] = get_city_network(city)
    return _network_cache[city]


@app.get("/api/network")
def network(city: str = "Mangaluru, India"):
    return _get_cached_network(city)


@app.get("/api/predict")
def predict(hour: int = 8, day_of_week: int = 1):
    if not (0 <= hour <= 23):
        raise HTTPException(status_code=400, detail="hour must be between 0 and 23")
    if not (0 <= day_of_week <= 6):
        raise HTTPException(status_code=400, detail="day_of_week must be between 0 and 6")
    return predict_speed(hour, day_of_week)


@app.get("/api/vehicles/state")
def vehicles(city: str = "Mangaluru, India", n: int = 40):
    net = _get_cached_network(city)
    return get_vehicle_state(net, n, time.time())

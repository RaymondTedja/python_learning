from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

stations = [
    {
        "station_name": "Pertamina Gatot Subroto",
        "fuel_type": "Pertalite",
        "price": 10000,
        "wait_time": 10,
        "city": "Medan"
    },
    {
        "station_name": "Shell Sudirman", 
        "fuel_type": "Pertamax",
        "price": 10500,
        "wait_time": 5,
        "city": "Medan"
    },
]

# Pydantic model
class StationSubmission(BaseModel):
    station_name: str
    fuel_type: str
    price: int
    wait_time: int
    city: str
    
# GET  /stations          → id, name, lat, lng only
# GET  /stations/{id}     → full details (cached on frontend)
# POST /stations/submit   → submit new data
# POST /ai/recommend      → AI advice button (paid feature)

@app.get("/")
def home():
    return {"message": "FuelTrack API is running!"}

@app.get("/stations")
def get_stations():
    return stations

@app.post("/stations/submit")
def submit_station(data: StationSubmission):
    return {"message": "Submission received!", "data": data}

    
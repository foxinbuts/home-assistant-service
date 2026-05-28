from fastapi import FastAPI, HTTPException

app = FastAPI(title="Sensor Simulator Service")

# Имитация базы данных датчиков на улице
OUTDOOR_DATA = {
    "day": {"temp_outside": 28.0, "humidity_outside": 40.0, "is_raining": False, "is_night": False},
    "night": {"temp_outside": 12.0, "humidity_outside": 85.0, "is_raining": True, "is_night": True},
}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/sensors/outdoor/{time_of_day}")
def get_outdoor_sensors(time_of_day: str):
    data = OUTDOOR_DATA.get(time_of_day.lower())
    if not data:
        raise HTTPException(status_code=404, detail="Invalid time of day. Choose 'day' or 'night'.")
    return data

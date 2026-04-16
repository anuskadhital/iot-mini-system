from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

data_store = []

@app.get("/")
def home():
    return {"message": "IoT System Running"}

@app.post("/data")
def receive_data(device_id: int, energy: float):
    entry = {
        "device_id": device_id,
        "energy": energy,
        "timestamp": datetime.now().isoformat()
    }
    data_store.append(entry)
    return {"status": "received", "data": entry}

@app.get("/stats")
def stats():
    if not data_store:
        return {"message": "No data yet"}

    energies = [d["energy"] for d in data_store]

    return {
        "total": len(data_store),
        "avg_energy": sum(energies) / len(energies),
        "max_energy": max(energies)
    }
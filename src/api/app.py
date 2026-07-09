from pathlib import Path

import ollama
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Driver Risk Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

project_root = Path(__file__).resolve().parents[2]

# ==========================
# Load Data
# ==========================

driver_summary = pd.read_csv(
    project_root / "outputs" / "driver_summary.csv"
)

driver_events = pd.read_csv(
    project_root / "outputs" / "driver_event_chains.csv"
)

driver_dataset = pd.read_csv(
    project_root / "data" / "processed" / "driver_dataset_labeled.csv"
)

# ==========================
# API
# ==========================

@app.get("/")
def home():
    return {"message": "Driver Risk Intelligence API Running"}

# --------------------------

@app.get("/drivers")
def get_drivers():
    return driver_summary.to_dict(orient="records")

# --------------------------

@app.get("/drivers/{driver_id}")
def get_driver(driver_id: int):

    driver = driver_summary[
        driver_summary.driver_id == driver_id
    ]

    if driver.empty:
        return {"error": "Driver not found"}

    return driver.iloc[0].to_dict()

# --------------------------

@app.get("/drivers/{driver_id}/trips")
def get_trips(driver_id: int):

    trips = driver_dataset[
        driver_dataset.driver_id == driver_id
    ]

    return trips.to_dict(orient="records")

# --------------------------

@app.get("/drivers/{driver_id}/event-chain")
def event_chain(driver_id: int):

    data = driver_events[
        driver_events.driver_id == driver_id
    ]

    return data.to_dict(orient="records")

# --------------------------

@app.get("/drivers/{driver_id}/coaching")
def coaching(driver_id: int):

    trip = driver_events[
        driver_events.driver_id == driver_id
    ].iloc[0]

    prompt = f"""
You are an expert road safety coach.

Driver Persona:
{trip['persona']}

Risk Score:
{trip['risk_score']}

Driving Event Chain:
{trip['event_chain']}

Write a coaching report.

Keep it under 150 words.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "coach": response["message"]["content"]
    }

# --------------------------

@app.get("/fleet/summary")
def fleet_summary():

    return {

        "drivers": len(driver_summary),

        "average_risk":
            round(driver_summary.avg_risk.mean(), 2),

        "average_safety":
            round(driver_summary.safety_score.mean(), 2),

        "highest_risk":
            round(driver_summary.avg_risk.max(), 2),

        "lowest_risk":
            round(driver_summary.avg_risk.min(), 2)

    }
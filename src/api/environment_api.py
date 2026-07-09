from pathlib import Path
import pandas as pd

from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/environment",
    tags=["Environment"]
)

# ---------------------------------------------------
# Load Environment Dataset
# ---------------------------------------------------

project_root = Path(__file__).resolve().parents[2]

DATASET = (
    project_root /
    "data" /
    "processed" /
    "environment_features.csv"
)


def load_dataset():

    if not DATASET.exists():
        raise HTTPException(
            status_code=404,
            detail="environment_features.csv not found. Run feature engineering first."
        )

    return pd.read_csv(DATASET)


# ---------------------------------------------------
# Health Check
# ---------------------------------------------------

@router.get("/health")
def health():

    return {
        "status": "running",
        "module": "Environment Intelligence",
        "dataset": str(DATASET)
    }


# ---------------------------------------------------
# Dataset Information
# ---------------------------------------------------

@router.get("/info")
def dataset_info():

    df = load_dataset()

    return {

        "rows": len(df),

        "columns": len(df.columns),

        "column_names": list(df.columns)

    }


# ---------------------------------------------------
# Complete Dataset
# ---------------------------------------------------

@router.get("/all")
def all_records(limit: int = 100):

    df = load_dataset()

    return df.head(limit).to_dict(
        orient="records"
    )

# ---------------------------------------------------
# High Risk Areas
# ---------------------------------------------------

@router.get("/high-risk-areas")
def high_risk_areas(top: int = 10):

    df = load_dataset()

    result = (
        df.groupby("area")["environment_risk_percentage"]
        .mean()
        .round(2)
        .sort_values(ascending=False)
        .head(top)
        .reset_index()
    )

    return result.to_dict(orient="records")

# ---------------------------------------------------
# Risk Distribution
# ---------------------------------------------------

@router.get("/risk-distribution")
def risk_distribution():

    df = load_dataset()

    result = (
        df["environment_risk_level"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "risk_level",
        "count"
    ]

    return result.to_dict(orient="records")

# ---------------------------------------------------
# Weather Analysis
# ---------------------------------------------------

@router.get("/weather-analysis")
def weather_analysis():

    df = load_dataset()

    result = (
        df.groupby("weather")
        .size()
        .reset_index(name="count")
    )

    return result.to_dict(orient="records")

# ---------------------------------------------------
# Road Quality
# ---------------------------------------------------

@router.get("/road-quality")
def road_quality():

    df = load_dataset()

    result = (
        df.groupby("road_quality")
        .size()
        .reset_index(name="count")
    )

    return result.to_dict(orient="records")

# ---------------------------------------------------
# AQI Analysis
# ---------------------------------------------------

@router.get("/aqi")
def aqi_analysis():

    df = load_dataset()

    result = (
        df.groupby("area")["aqi"]
        .mean()
        .round(2)
        .reset_index()
        .sort_values("aqi", ascending=False)
    )

    return result.to_dict(orient="records")

# ---------------------------------------------------
# Water Logging Analysis
# ---------------------------------------------------

@router.get("/waterlogging")
def waterlogging():

    df = load_dataset()

    filtered = df[
        df["water_logging_area"] == "Yes"
    ]

    result = (
        filtered.groupby("area")
        .size()
        .reset_index(name="waterlogged_trips")
        .sort_values(
            by="waterlogged_trips",
            ascending=False
        )
    )

    return result.to_dict(orient="records")


# ---------------------------------------------------
# Traffic Analysis
# ---------------------------------------------------

@router.get("/traffic")
def traffic_analysis():

    df = load_dataset()

    result = (
        df["traffic_density"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "traffic_density",
        "count"
    ]

    return result.to_dict(
        orient="records"
    )

# ---------------------------------------------------
# Time Analysis
# ---------------------------------------------------

@router.get("/time-analysis")
def time_analysis():

    df = load_dataset()

    result = (
        df.groupby("time_of_day")["environment_risk_percentage"]
        .mean()
        .round(2)
        .reset_index()
    )

    return result.to_dict(orient="records")

# ---------------------------------------------------
# Dangerous Roads
# ---------------------------------------------------

@router.get("/dangerous-roads")
def dangerous_roads(top: int = 10):

    df = load_dataset()

    result = (
        df.groupby("road_name")["environment_risk_percentage"]
        .mean()
        .round(2)
        .sort_values(ascending=False)
        .head(top)
        .reset_index()
    )

    return result.to_dict(orient="records")

# ---------------------------------------------------
# Risk Distribution
# ---------------------------------------------------

@router.get("/risk-distribution")
def risk_distribution():

    df = load_dataset()

    result = (
        df["environment_risk_level"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "risk_level",
        "count"
    ]

    return result.to_dict(orient="records")


# ---------------------------------------------------
# Road Quality Analysis
# ---------------------------------------------------

@router.get("/road-quality")
def road_quality():

    df = load_dataset()

    result = (
        df["road_quality"]
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "road_quality",
        "count"
    ]

    return result.to_dict(orient="records")


# ---------------------------------------------------
# AQI Analysis
# ---------------------------------------------------

@router.get("/aqi")
def aqi_analysis():

    df = load_dataset()

    result = (
        df.groupby("area")["aqi"]
        .mean()
        .round(2)
        .sort_values(ascending=False)
        .reset_index()
    )

    return result.to_dict(orient="records")


# ---------------------------------------------------
# Water Logging Analysis
# ---------------------------------------------------

@router.get("/waterlogging")
def waterlogging():

    df = load_dataset()

    filtered = df[
        df["water_logging_flag"] == 1
    ]

    result = (
        filtered.groupby("area")
        .size()
        .reset_index(name="waterlogged_trips")
        .sort_values(
            by="waterlogged_trips",
            ascending=False
        )
    )

    return result.to_dict(
        orient="records"
    )


# ---------------------------------------------------
# Time of Day Analysis
# ---------------------------------------------------

@router.get("/time-analysis")
def time_analysis():

    df = load_dataset()

    result = (
        df.groupby("time_of_day")[
            "environment_risk_percentage"
        ]
        .mean()
        .round(2)
        .reset_index()
    )

    return result.to_dict(
        orient="records"
    )


# ---------------------------------------------------
# Top Dangerous Roads
# ---------------------------------------------------

@router.get("/dangerous-roads")
def dangerous_roads(top: int = 10):

    df = load_dataset()

    result = (
        df.groupby("road_name")[
            "environment_risk_percentage"
        ]
        .mean()
        .sort_values(
            ascending=False
        )
        .head(top)
        .reset_index()
    )

    return result.to_dict(
        orient="records"
    )

# ---------------------------------------------------
# Dashboard Summary
# ---------------------------------------------------

@router.get("/dashboard-summary")
def dashboard_summary():

    df = load_dataset()

    return {

        "total_trips": int(len(df)),

        "average_environment_risk": round(
            df["environment_risk_percentage"].mean(), 2
        ),

        "average_aqi": round(
            df["aqi"].mean(), 2
        ),

        "average_temperature": round(
            df["temperature_c"].mean(), 2
        ),

        "waterlogged_trips": int(
            (df["water_logging_flag"] == 1).sum()
        ),

        "blackspot_trips": int(
            (df["accident_blackspot"] == "Yes").sum()
        )
    }

import random

# ---------------------------------------------------
# Live Risk
# ---------------------------------------------------

@router.get("/live-risk")
def live_risk():

    return {

        "risk_percentage":
            round(
                random.uniform(10,95),
                2
            )

    }


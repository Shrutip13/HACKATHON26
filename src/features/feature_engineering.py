from pathlib import Path

import pandas as pd
import numpy as np


def calculate_context_severity(row):
    score = 0

    # Weather
    if row["weather"] == "Rain":
        score += 2
    elif row["weather"] == "Fog":
        score += 3

    # Traffic
    if row["traffic_density"] == "Medium":
        score += 1
    elif row["traffic_density"] == "High":
        score += 2

    # Road Type
    if row["road_type"] == "Highway":
        score += 1

    # Time of Day
    if row["time_of_day"] == "Night":
        score += 2

    return score


def engineer_features(drivers, trips, behaviour):

    df = trips.merge(drivers, on="driver_id")

    df = df.merge(
        behaviour,
        on=["driver_id", "trip_id"]
    )

    # ----------------------------
    # Total harsh events
    # ----------------------------

    df["total_harsh_events"] = (
        df["harsh_brake_count"]
        + df["harsh_acceleration_count"]
    )

    # ----------------------------
    # Engineered Features
    # ----------------------------

    df["harsh_events_per_km"] = (
        df["total_harsh_events"]
        / df["trip_distance_km"]
    )

    df["harsh_events_per_minute"] = (
        df["total_harsh_events"]
        / df["trip_duration_minutes"]
    )

    df["speeding_percentage"] = (
        df["speeding_events"]
        / df["trip_distance_km"]
    )

    df["distraction_rate"] = (
        df["distraction_events"]
        / df["trip_duration_minutes"]
    )

    df["lane_departure_rate"] = (
        df["lane_departure_count"]
        / df["trip_distance_km"]
    )

    # Context Severity

    df["context_severity"] = df.apply(
        calculate_context_severity,
        axis=1
    )

    # Replace NaN / inf values

    df.replace([np.inf, -np.inf], 0, inplace=True)

    df.fillna(0, inplace=True)

    return df


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    drivers = pd.read_csv(
        project_root / "data" / "synthetic" / "drivers.csv"
    )

    trips = pd.read_csv(
        project_root / "data" / "synthetic" / "trips.csv"
    )

    behaviour = pd.read_csv(
        project_root / "data" / "synthetic" / "behaviour.csv"
    )

    dataset = engineer_features(
        drivers,
        trips,
        behaviour
    )

    output_dir = project_root / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    dataset.to_csv(
        output_dir / "driver_dataset.csv",
        index=False
    )

    print(dataset.head())

    print("\nDataset Shape:", dataset.shape)

    print("\nSaved to data/processed/driver_dataset.csv")
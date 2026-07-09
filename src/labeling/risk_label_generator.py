from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


FEATURES = [
    "harsh_brake_count",
    "harsh_acceleration_count",
    "speeding_events",
    "lane_departure_count",
    "distraction_events",
    "following_distance_violations",
    "steering_variance",
    "throttle_variance"
]


def calculate_risk(dataset, personal_baseline, population_baseline):

    df = dataset.copy()

    # ----------------------------
    # Merge Personal Baseline
    # ----------------------------

    personal = personal_baseline.copy()

    rename = {}

    for col in FEATURES:
        rename[col] = col + "_baseline"

    personal.rename(columns=rename, inplace=True)

    df = df.merge(
        personal,
        on="driver_id",
        how="left"
    )

    # ----------------------------
    # Personal Deviation
    # ----------------------------

    personal_score = 0

    for col in FEATURES:

        personal_score += (
            abs(df[col] - df[col + "_baseline"])
        )

    # ----------------------------
    # Population Deviation
    # ----------------------------

    population_score = 0

    for col in FEATURES:

        population_score += (
            abs(df[col] - population_baseline[col])
        )

    # ----------------------------
    # Context Score
    # ----------------------------

    context_score = df["context_severity"]

    # ----------------------------
    # Anomaly Score
    # ----------------------------

    anomaly_score = df["anomaly_score"]

    # ----------------------------
    # Final Adaptive Score
    # ----------------------------

    raw_score = (

        personal_score * 0.35 +

        population_score * 0.25 +

        context_score * 0.20 +

        anomaly_score * 10 * 0.20

    )

    scaler = MinMaxScaler((0, 100))

    df["risk_score"] = scaler.fit_transform(
        raw_score.values.reshape(-1, 1)
    )

    df["risk_score"] = df["risk_score"].round(2)

    return df


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    dataset = pd.read_csv(
        project_root /
        "data" /
        "processed" /
        "driver_dataset_anomaly.csv"
    )

    personal = pd.read_csv(
        project_root /
        "data" /
        "processed" /
        "personal_baseline.csv"
    )

    population = pd.read_csv(
        project_root /
        "data" /
        "processed" /
        "population_baseline.csv",
        index_col=0
    ).iloc[:, 0]

    labeled = calculate_risk(
        dataset,
        personal,
        population
    )

    labeled.to_csv(
        project_root /
        "data" /
        "processed" /
        "driver_dataset_labeled.csv",
        index=False
    )

    print("\nRisk Score Preview\n")

    print(
        labeled[
            [
                "driver_id",
                "trip_id",
                "risk_score"
            ]
        ].head()
    )

    print("\nStatistics\n")

    print(labeled["risk_score"].describe())
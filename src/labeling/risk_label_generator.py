from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def generate_risk_score(df):

    # -----------------------------
    # Behaviour Score
    # -----------------------------

    behaviour = (

        df["harsh_brake_count"] * 3 +

        df["harsh_acceleration_count"] * 2 +

        df["speeding_events"] * 4 +

        df["lane_departure_count"] * 5 +

        df["distraction_events"] * 5 +

        df["following_distance_violations"] * 3

    )

    # -----------------------------
    # Stability Score
    # -----------------------------

    stability = (

        df["steering_variance"] * 10 +

        df["throttle_variance"] * 10

    )

    # -----------------------------
    # Final Raw Score
    # -----------------------------

    raw_score = (

        behaviour * 0.6 +

        df["context_severity"] * 2 +

        stability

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
        "driver_dataset.csv"
    )

    labeled = generate_risk_score(dataset)

    labeled.to_csv(

        project_root /
        "data" /
        "processed" /
        "driver_dataset_labeled.csv",

        index=False

    )

    print(labeled[[
        "driver_id",
        "trip_id",
        "risk_score"
    ]].head())

    print("\nRisk Score Statistics\n")

    print(labeled["risk_score"].describe())
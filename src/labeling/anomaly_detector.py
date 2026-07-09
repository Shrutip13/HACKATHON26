from pathlib import Path

import pandas as pd

from sklearn.ensemble import IsolationForest


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    df = pd.read_csv(
        project_root /
        "data" /
        "processed" /
        "driver_dataset.csv"
    )

    features = [

        "harsh_brake_count",

        "harsh_acceleration_count",

        "speeding_events",

        "lane_departure_count",

        "distraction_events",

        "following_distance_violations",

        "steering_variance",

        "throttle_variance"

    ]

    model = IsolationForest(

        contamination=0.05,

        random_state=42

    )

    model.fit(df[features])

    scores = model.decision_function(df[features])

    df["anomaly_score"] = 1 - scores

    df.to_csv(

        project_root /
        "data" /
        "processed" /
        "driver_dataset_anomaly.csv",

        index=False

    )

    print(df[["trip_id", "anomaly_score"]].head())
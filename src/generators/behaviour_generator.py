import random
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)


# -------------------------
# Persona Behaviour Profiles
# -------------------------

PERSONA_PROFILE = {

    "Safe": {
        "harsh_brake": 1,
        "harsh_acceleration": 1,
        "speeding": 0,
        "lane_departure": 0,
        "distraction": 0,
        "tailgating": 0
    },

    "Average": {
        "harsh_brake": 3,
        "harsh_acceleration": 3,
        "speeding": 2,
        "lane_departure": 1,
        "distraction": 1,
        "tailgating": 1
    },

    "Aggressive": {
        "harsh_brake": 8,
        "harsh_acceleration": 10,
        "speeding": 12,
        "lane_departure": 2,
        "distraction": 1,
        "tailgating": 8
    },

    "Distracted": {
        "harsh_brake": 4,
        "harsh_acceleration": 3,
        "speeding": 3,
        "lane_departure": 5,
        "distraction": 8,
        "tailgating": 2
    },

    "Fatigued": {
        "harsh_brake": 5,
        "harsh_acceleration": 2,
        "speeding": 2,
        "lane_departure": 6,
        "distraction": 2,
        "tailgating": 2
    }

}


# -------------------------
# Behaviour Generator
# -------------------------

def generate_behaviour(drivers_df, trips_df):

    merged = trips_df.merge(
        drivers_df,
        on="driver_id"
    )

    rows = []

    for _, row in merged.iterrows():

        profile = PERSONA_PROFILE[row["persona"]]

        harsh_brake = np.random.poisson(profile["harsh_brake"])

        harsh_acc = np.random.poisson(profile["harsh_acceleration"])

        speeding = np.random.poisson(profile["speeding"])

        lane = np.random.poisson(profile["lane_departure"])

        distraction = np.random.poisson(profile["distraction"])

        tail = np.random.poisson(profile["tailgating"])


        # -------------------------
        # Context Adjustments
        # -------------------------

        if row["weather"] == "Rain":
            harsh_brake += 2

        if row["weather"] == "Fog":
            lane += 2

        if row["traffic_density"] == "High":
            harsh_brake += 1

        if row["road_type"] == "Highway":
            speeding += 2

        if row["time_of_day"] == "Night":
            lane += 1
            distraction += 1


        steering_variance = round(
            np.random.normal(0.4 + lane * 0.05, 0.05),
            3
        )

        throttle_variance = round(
            np.random.normal(0.5 + harsh_acc * 0.04, 0.05),
            3
        )

        rows.append({

            "trip_id": row["trip_id"],

            "driver_id": row["driver_id"],

            "harsh_brake_count": harsh_brake,

            "harsh_acceleration_count": harsh_acc,

            "speeding_events": speeding,

            "lane_departure_count": lane,

            "distraction_events": distraction,

            "following_distance_violations": tail,

            "steering_variance": steering_variance,

            "throttle_variance": throttle_variance

        })

    return pd.DataFrame(rows)


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    drivers = pd.read_csv(
        project_root / "data" / "synthetic" / "drivers.csv"
    )

    trips = pd.read_csv(
        project_root / "data" / "synthetic" / "trips.csv"
    )

    behaviour = generate_behaviour(
        drivers,
        trips
    )

    output_dir = project_root / "data" / "synthetic"

    behaviour.to_csv(
        output_dir / "behaviour.csv",
        index=False
    )

    print(behaviour.head())

    print(f"\nGenerated {len(behaviour)} behaviour records.")
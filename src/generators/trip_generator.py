import random
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

WEATHER = ["Clear", "Rain", "Fog"]
ROAD_TYPES = ["City", "Highway", "Rural"]
TRAFFIC = ["Low", "Medium", "High"]
TIME_OF_DAY = ["Morning", "Afternoon", "Evening", "Night"]

WEATHER_W = [0.7, 0.2, 0.1]
ROAD_W = [0.5, 0.3, 0.2]
TRAFFIC_W = [0.4, 0.4, 0.2]
TIME_W = [0.3, 0.3, 0.2, 0.2]

SPEED_LIMITS = {
    "City": 50,
    "Highway": 100,
    "Rural": 80
}


def generate_trips(drivers_df, trips_per_driver=40):

    trips = []
    trip_id = 1

    for _, driver in drivers_df.iterrows():

        for _ in range(trips_per_driver):

            road = random.choices(ROAD_TYPES, ROAD_W)[0]
            weather = random.choices(WEATHER, WEATHER_W)[0]
            traffic = random.choices(TRAFFIC, TRAFFIC_W)[0]
            time = random.choices(TIME_OF_DAY, TIME_W)[0]

            distance = round(np.random.uniform(5, 80), 2)

            if road == "City":
                avg_speed = np.random.uniform(30, 50)
            elif road == "Highway":
                avg_speed = np.random.uniform(70, 100)
            else:
                avg_speed = np.random.uniform(45, 75)

            if weather == "Rain":
                avg_speed *= 0.85

            elif weather == "Fog":
                avg_speed *= 0.75

            if traffic == "High":
                avg_speed *= 0.70

            elif traffic == "Medium":
                avg_speed *= 0.90

            avg_speed = round(avg_speed, 1)

            max_speed = round(avg_speed + np.random.uniform(5, 20), 1)

            duration = round(distance / avg_speed * 60, 1)

            trips.append({

                "trip_id": trip_id,

                "driver_id": driver["driver_id"],

                "trip_distance_km": distance,

                "trip_duration_minutes": duration,

                "average_speed": avg_speed,

                "maximum_speed": max_speed,

                "road_type": road,

                "weather": weather,

                "traffic_density": traffic,

                "time_of_day": time,

                "speed_limit": SPEED_LIMITS[road]

            })

            trip_id += 1

    return pd.DataFrame(trips)


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    drivers = pd.read_csv(project_root / "data" / "synthetic" / "drivers.csv")

    trips = generate_trips(drivers)

    output_dir = project_root / "data" / "synthetic"
    output_dir.mkdir(parents=True, exist_ok=True)

    trips.to_csv(output_dir / "trips.csv", index=False)

    print(trips.head())

    print(f"\nGenerated {len(trips)} trips successfully.")
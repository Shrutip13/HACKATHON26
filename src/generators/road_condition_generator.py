import pandas as pd
import numpy as np
import random
from pathlib import Path

# -----------------------------------
# Configuration
# -----------------------------------

NUM_TRIPS = 100000
RANDOM_SEED = 42

random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# -----------------------------------
# Road Type Configuration
# -----------------------------------

ROAD_CONFIG = {

    "Highway": {
        "lanes": [4, 6],
        "road_width": [14, 24],
        "speed_breakers": [0, 1],
        "curves": [0, 2],
        "potholes": [0, 3],
        "divider": "Yes"
    },

    "Expressway": {
        "lanes": [6, 8],
        "road_width": [22, 32],
        "speed_breakers": [0, 0],
        "curves": [0, 1],
        "potholes": [0, 1],
        "divider": "Yes"
    },

    "Urban": {
        "lanes": [2, 4],
        "road_width": [8, 16],
        "speed_breakers": [2, 8],
        "curves": [0, 3],
        "potholes": [1, 8],
        "divider": random.choice(["Yes","No"])
    },

    "Residential": {
        "lanes": [2, 2],
        "road_width": [6, 10],
        "speed_breakers": [5, 12],
        "curves": [1, 5],
        "potholes": [2, 10],
        "divider": "No"
    },

    "Industrial": {
        "lanes": [2, 4],
        "road_width": [10, 18],
        "speed_breakers": [0, 2],
        "curves": [0, 3],
        "potholes": [2, 12],
        "divider": random.choice(["Yes","No"])
    },

    "Ghat": {
        "lanes": [2, 2],
        "road_width": [6, 10],
        "speed_breakers": [0, 2],
        "curves": [10, 35],
        "potholes": [3, 15],
        "divider": random.choice(["Yes","No"])
    }
}

ROAD_QUALITY = [
    "Excellent",
    "Good",
    "Average",
    "Poor"
]

SURFACE = [
    "Asphalt",
    "Concrete",
    "Gravel"
]

# -----------------------------------
# Load Location Dataset
# -----------------------------------

location_file = Path("data/synthetic/location.csv")

if not location_file.exists():
    raise FileNotFoundError(
        "location.csv not found. Run location_generator.py first."
    )

location_df = pd.read_csv(location_file)

records = []

# -----------------------------------
# Generate Road Conditions
# -----------------------------------

for _, row in location_df.iterrows():

    road_type = row["road_type"]

    cfg = ROAD_CONFIG.get(road_type, ROAD_CONFIG["Urban"])

    potholes = random.randint(
        cfg["potholes"][0],
        cfg["potholes"][1]
    )

    # Determine road quality from potholes
    if potholes <= 1:
        quality = "Excellent"
    elif potholes <= 4:
        quality = "Good"
    elif potholes <= 8:
        quality = "Average"
    else:
        quality = "Poor"

    records.append({

        "trip_id": row["trip_id"],

        "road_name": f"{row['area']} Main Road",

        "road_type": road_type,

        "number_of_lanes":
            random.randint(
                cfg["lanes"][0],
                cfg["lanes"][1]
            ),

        "road_width_m":
            random.randint(
                cfg["road_width"][0],
                cfg["road_width"][1]
            ),

        "speed_breakers":
            random.randint(
                cfg["speed_breakers"][0],
                cfg["speed_breakers"][1]
            ),

        "curve_count":
            random.randint(
                cfg["curves"][0],
                cfg["curves"][1]
            ),

        "pothole_count": potholes,

        "road_quality": quality,

        "road_surface":
            random.choice(SURFACE),

        "divider_present":
            cfg["divider"],

        "traffic_signals":
            random.randint(0,8),

        "construction_zone":
            np.random.choice(
                ["Yes","No"],
                p=[0.15,0.85]
            ),

        "accident_prone":
            row["accident_blackspot"]

    })

# -----------------------------------
# Save
# -----------------------------------

road_df = pd.DataFrame(records)

output_dir = Path("data/synthetic")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "road_conditions.csv"

road_df.to_csv(output_file,index=False)

print("="*60)
print("Road Condition Dataset Generated")
print("="*60)

print(road_df.head())

print(f"\nRows Generated : {len(road_df)}")
print(f"Saved To : {output_file}")
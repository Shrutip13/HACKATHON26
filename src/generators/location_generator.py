import pandas as pd
import random
from pathlib import Path
import numpy as np

# ----------------------------
# Configuration
# ----------------------------

NUM_TRIPS = 100000
RANDOM_SEED = 42

random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# ----------------------------
# Pune Locations Database
# ----------------------------

LOCATIONS = [

    {
        "area":"Hadapsar",
        "latitude":18.5089,
        "longitude":73.9260,
        "zone":"Urban",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.45,
        "blackspot":0.30,
        "traffic":"High"
    },

    {
        "area":"Katraj",
        "latitude":18.4529,
        "longitude":73.8587,
        "zone":"Urban",
        "road_type":"Ghat",
        "speed_limit":40,
        "waterlogging":0.15,
        "blackspot":0.55,
        "traffic":"High"
    },

    {
        "area":"Baner",
        "latitude":18.5590,
        "longitude":73.7868,
        "zone":"Urban",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.12,
        "blackspot":0.15,
        "traffic":"Medium"
    },

    {
        "area":"Hinjewadi",
        "latitude":18.5912,
        "longitude":73.7389,
        "zone":"IT Hub",
        "road_type":"Highway",
        "speed_limit":80,
        "waterlogging":0.10,
        "blackspot":0.20,
        "traffic":"High"
    },

    {
        "area":"Kharadi",
        "latitude":18.5510,
        "longitude":73.9470,
        "zone":"IT Hub",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.18,
        "blackspot":0.12,
        "traffic":"High"
    },

    {
        "area":"Wakad",
        "latitude":18.5980,
        "longitude":73.7640,
        "zone":"Urban",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.08,
        "blackspot":0.18,
        "traffic":"Medium"
    },

    {
        "area":"Pimpri",
        "latitude":18.6298,
        "longitude":73.7997,
        "zone":"Industrial",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.22,
        "blackspot":0.26,
        "traffic":"High"
    },

    {
        "area":"Chinchwad",
        "latitude":18.6298,
        "longitude":73.7997,
        "zone":"Industrial",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.18,
        "blackspot":0.20,
        "traffic":"High"
    },

    {
        "area":"Shivajinagar",
        "latitude":18.5308,
        "longitude":73.8475,
        "zone":"City Center",
        "road_type":"Urban",
        "speed_limit":50,
        "waterlogging":0.20,
        "blackspot":0.30,
        "traffic":"Very High"
    },

    {
        "area":"Swargate",
        "latitude":18.5010,
        "longitude":73.8630,
        "zone":"City Center",
        "road_type":"Urban",
        "speed_limit":50,
        "waterlogging":0.28,
        "blackspot":0.34,
        "traffic":"Very High"
    },

    {
        "area":"Viman Nagar",
        "latitude":18.5679,
        "longitude":73.9143,
        "zone":"Urban",
        "road_type":"Urban",
        "speed_limit":60,
        "waterlogging":0.10,
        "blackspot":0.18,
        "traffic":"High"
    },

    {
        "area":"Kothrud",
        "latitude":18.5074,
        "longitude":73.8077,
        "zone":"Residential",
        "road_type":"Urban",
        "speed_limit":50,
        "waterlogging":0.10,
        "blackspot":0.12,
        "traffic":"Medium"
    }
]

# ----------------------------
# Generate Dataset
# ----------------------------

records = []

for trip in range(1, NUM_TRIPS + 1):

    loc = random.choice(LOCATIONS)

    school_zone = np.random.choice(
        ["Yes","No"],
        p=[0.18,0.82]
    )

    hospital_zone = np.random.choice(
        ["Yes","No"],
        p=[0.12,0.88]
    )

    water_logging = np.random.choice(
        ["Yes","No"],
        p=[loc["waterlogging"],1-loc["waterlogging"]]
    )

    accident_blackspot = np.random.choice(
        ["Yes","No"],
        p=[loc["blackspot"],1-loc["blackspot"]]
    )

    record = {

        "trip_id":f"T{trip:06d}",

        "area":loc["area"],

        "latitude":round(
            loc["latitude"]+random.uniform(-0.005,0.005),
            6
        ),

        "longitude":round(
            loc["longitude"]+random.uniform(-0.005,0.005),
            6
        ),

        "zone":loc["zone"],

        "road_type":loc["road_type"],

        "speed_limit":loc["speed_limit"],

        "traffic_level":loc["traffic"],

        "school_zone":school_zone,

        "hospital_zone":hospital_zone,

        "water_logging_area":water_logging,

        "accident_blackspot":accident_blackspot

    }

    records.append(record)

# ----------------------------
# Create DataFrame
# ----------------------------

df = pd.DataFrame(records)

# ----------------------------
# Save
# ----------------------------

output_dir = Path("data/synthetic")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "location.csv"

df.to_csv(output_file,index=False)

print("=================================")
print("Location Dataset Generated")
print("=================================")
print(df.head())

print(f"\nRows : {len(df)}")
print(f"Saved : {output_file}")
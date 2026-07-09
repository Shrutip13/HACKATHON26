import pandas as pd
import numpy as np
from faker import Faker
import random
from pathlib import Path

fake = Faker("en_IN")

# ----------------------------
# Configuration
# ----------------------------

NUM_TRIPS = 100000
RANDOM_SEED = 42

random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# ----------------------------
# Choices
# ----------------------------

weather_choices = [
    "Sunny",
    "Cloudy",
    "Rainy",
    "Storm",
    "Fog"
]

weather_prob = [
    0.45,
    0.20,
    0.20,
    0.05,
    0.10
]

traffic_choices = [
    "Low",
    "Medium",
    "High"
]

traffic_prob = [
    0.30,
    0.50,
    0.20
]

road_type_choices = [
    "Highway",
    "Urban",
    "Rural",
    "Expressway"
]

road_condition_choices = [
    "Dry",
    "Wet",
    "Slippery",
    "Potholes"
]

visibility_choices = [
    "Excellent",
    "Good",
    "Moderate",
    "Poor"
]

lighting_choices = [
    "Daylight",
    "Street Light",
    "Dark"
]

time_choices = [
    "Morning",
    "Afternoon",
    "Evening",
    "Night"
]

day_choices = [
    "Weekday",
    "Weekend"
]

severity_choices = [
    "None",
    "Low",
    "Medium",
    "High"
]

# ----------------------------
# Generate
# ----------------------------

records = []

for trip in range(1, NUM_TRIPS + 1):

    weather = np.random.choice(weather_choices, p=weather_prob)

    if weather == "Sunny":
        temperature = random.randint(25, 42)
        humidity = random.randint(20, 55)

    elif weather == "Cloudy":
        temperature = random.randint(20, 35)
        humidity = random.randint(40, 70)

    elif weather == "Rainy":
        temperature = random.randint(18, 30)
        humidity = random.randint(75, 100)

    elif weather == "Storm":
        temperature = random.randint(18, 28)
        humidity = random.randint(80, 100)

    else:
        temperature = random.randint(10, 22)
        humidity = random.randint(80, 100)

    road_type = random.choice(road_type_choices)

    if road_type == "Highway":
        speed_limit = 100

    elif road_type == "Expressway":
        speed_limit = 120

    elif road_type == "Urban":
        speed_limit = 60

    else:
        speed_limit = 40

    water_logging = np.random.choice(
        ["Yes", "No"],
        p=[0.08, 0.92]
    )

    if water_logging == "Yes":
        severity = np.random.choice(
            ["Low", "Medium", "High"],
            p=[0.5, 0.3, 0.2]
        )
    else:
        severity = "None"

    record = {

        "trip_id": f"T{trip:06d}",

        "weather": weather,

        "temperature_c": temperature,

        "humidity": humidity,

        "traffic_density":
            np.random.choice(
                traffic_choices,
                p=traffic_prob
            ),

        "road_type": road_type,

        "road_condition":
            random.choice(
                road_condition_choices
            ),

        "visibility":
            random.choice(
                visibility_choices
            ),

        "water_logging": water_logging,

        "water_logging_severity": severity,

        "school_zone":
            np.random.choice(
                ["Yes", "No"],
                p=[0.15, 0.85]
            ),

        "hospital_zone":
            np.random.choice(
                ["Yes", "No"],
                p=[0.08, 0.92]
            ),

        "construction_zone":
            np.random.choice(
                ["Yes", "No"],
                p=[0.10, 0.90]
            ),

        "accident_blackspot":
            np.random.choice(
                ["Yes", "No"],
                p=[0.12, 0.88]
            ),

        "time_of_day":
            random.choice(
                time_choices
            ),

        "day_type":
            random.choice(
                day_choices
            ),

        "lighting":
            random.choice(
                lighting_choices
            ),

        "wind_speed":
            random.randint(2, 40),

        "aqi":
            random.randint(20, 250),

        "speed_limit": speed_limit
    }

    records.append(record)

# ----------------------------
# DataFrame
# ----------------------------

df = pd.DataFrame(records)

# ----------------------------
# Save
# ----------------------------

output_dir = Path("data/synthetic")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "environment.csv"

df.to_csv(output_file, index=False)

print(f"Generated {len(df)} records")
print(f"Saved to {output_file}")

print(df.head())
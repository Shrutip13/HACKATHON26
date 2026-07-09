import pandas as pd
import numpy as np
import random
from pathlib import Path

# ==========================================
# Configuration
# ==========================================

RANDOM_SEED = 42
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# ==========================================
# Read Location Dataset
# ==========================================

location_path = Path("data/synthetic/location.csv")

if not location_path.exists():
    raise FileNotFoundError(
        "Run location_generator.py first!"
    )

location_df = pd.read_csv(location_path)

# ==========================================
# Seasons
# ==========================================

SEASONS = {
    "Summer": ["Sunny", "Cloudy"],
    "Monsoon": ["Rainy", "Cloudy", "Storm"],
    "Winter": ["Sunny", "Fog", "Cloudy"]
}

season_probability = [0.35, 0.40, 0.25]

records = []

# ==========================================
# Generate Weather
# ==========================================

for _, row in location_df.iterrows():

    season = np.random.choice(
        list(SEASONS.keys()),
        p=season_probability
    )

    weather = random.choice(
        SEASONS[season]
    )

    # -----------------------------
    # Temperature
    # -----------------------------

    if season == "Summer":
        temperature = random.randint(30, 42)

    elif season == "Monsoon":
        temperature = random.randint(22, 30)

    else:
        temperature = random.randint(12, 25)

    # -----------------------------
    # Humidity
    # -----------------------------

    if weather == "Rainy":
        humidity = random.randint(80, 100)

    elif weather == "Storm":
        humidity = random.randint(85, 100)

    elif weather == "Fog":
        humidity = random.randint(75, 95)

    else:
        humidity = random.randint(35, 70)

    # -----------------------------
    # Rainfall
    # -----------------------------

    if weather == "Rainy":
        rainfall = round(random.uniform(5, 80), 1)

    elif weather == "Storm":
        rainfall = round(random.uniform(30, 150), 1)

    else:
        rainfall = 0.0

    # -----------------------------
    # Visibility
    # -----------------------------

    if weather == "Fog":
        visibility = random.randint(30, 150)

    elif weather == "Rainy":
        visibility = random.randint(100, 400)

    elif weather == "Storm":
        visibility = random.randint(50, 250)

    else:
        visibility = random.randint(500, 1500)

    # -----------------------------
    # Wind Speed
    # -----------------------------

    if weather == "Storm":
        wind_speed = random.randint(35, 80)

    elif weather == "Rainy":
        wind_speed = random.randint(15, 40)

    else:
        wind_speed = random.randint(5, 20)

    # -----------------------------
    # Fog
    # -----------------------------

    fog = "Yes" if weather == "Fog" else "No"

    # -----------------------------
    # AQI
    # -----------------------------

    area = row["area"]

    if area in ["Hinjewadi", "Hadapsar", "Pimpri"]:
        aqi = random.randint(120, 250)

    elif area in ["Baner", "Kothrud"]:
        aqi = random.randint(70, 150)

    else:
        aqi = random.randint(80, 180)

    # -----------------------------
    # UV Index
    # -----------------------------

    if season == "Summer":
        uv = random.randint(7, 11)

    elif season == "Monsoon":
        uv = random.randint(2, 6)

    else:
        uv = random.randint(3, 7)

    # -----------------------------
    # Cloud Cover
    # -----------------------------

    if weather == "Sunny":
        cloud = random.randint(0, 20)

    elif weather == "Cloudy":
        cloud = random.randint(40, 80)

    else:
        cloud = random.randint(80, 100)

    records.append({

        "trip_id": row["trip_id"],

        "season": season,

        "weather": weather,

        "temperature_c": temperature,

        "humidity_percent": humidity,

        "rainfall_mm": rainfall,

        "visibility_m": visibility,

        "wind_speed_kmh": wind_speed,

        "fog": fog,

        "aqi": aqi,

        "uv_index": uv,

        "cloud_cover_percent": cloud

    })

# ==========================================
# Save CSV
# ==========================================

weather_df = pd.DataFrame(records)

output_dir = Path("data/synthetic")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "weather.csv"

weather_df.to_csv(output_file, index=False)

print("=" * 60)
print("Weather Dataset Generated")
print("=" * 60)

print(weather_df.head())

print(f"\nRows : {len(weather_df)}")
print(f"Saved : {output_file}")
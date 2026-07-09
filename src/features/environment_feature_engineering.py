from pathlib import Path
import pandas as pd
import numpy as np


# ============================================================
# Risk Mapping Functions
# ============================================================

def weather_risk(weather):
    mapping = {
        "Sunny": 1,
        "Cloudy": 2,
        "Rainy": 7,
        "Storm": 10,
        "Fog": 8
    }
    return mapping.get(weather, 3)


def road_quality_risk(quality):
    mapping = {
        "Excellent": 1,
        "Good": 3,
        "Average": 6,
        "Poor": 10
    }
    return mapping.get(quality, 5)


def traffic_risk(level):
    mapping = {
        "Low": 2,
        "Medium": 5,
        "High": 8,
        "Very High": 10
    }
    return mapping.get(level, 5)


def visibility_risk(visibility):

    if visibility >= 1000:
        return 1

    elif visibility >= 500:
        return 3

    elif visibility >= 200:
        return 6

    else:
        return 10


def waterlogging_risk(value):
    if value == "Yes":
        return 10
    return 0


def blackspot_risk(value):
    if value == "Yes":
        return 10
    return 0


def construction_risk(value):
    if value == "Yes":
        return 5
    return 0


def school_zone_risk(value):
    if value == "Yes":
        return 6
    return 0


def hospital_zone_risk(value):
    if value == "Yes":
        return 4
    return 0


def aqi_risk(aqi):

    if aqi <= 50:
        return 1

    elif aqi <= 100:
        return 3

    elif aqi <= 150:
        return 5

    elif aqi <= 200:
        return 7

    else:
        return 10


def wind_risk(speed):

    if speed <= 20:
        return 1

    elif speed <= 40:
        return 4

    elif speed <= 60:
        return 7

    return 10


# ============================================================
# Load all datasets
# ============================================================

def load_environment_data():

    project_root = Path(__file__).resolve().parents[2]

    environment = pd.read_csv(
        project_root / "data" / "synthetic" / "environment.csv"
    )

    location = pd.read_csv(
        project_root / "data" / "synthetic" / "location.csv"
    )

    weather = pd.read_csv(
        project_root / "data" / "synthetic" / "weather.csv"
    )

    road = pd.read_csv(
        project_root / "data" / "synthetic" / "road_conditions.csv"
    )

    return environment, location, weather, road


# ============================================================
# Merge all datasets
# ============================================================

def merge_environment_data():

    environment, location, weather, road = load_environment_data()

    df = environment.merge(
        location,
        on="trip_id",
        suffixes=("", "_loc")
    )

    df = df.merge(
        weather,
        on="trip_id",
        suffixes=("", "_weather")
    )

    df = df.merge(
        road,
        on="trip_id",
        suffixes=("", "_road")
    )

    # Remove duplicate columns if any

    df = df.loc[:, ~df.columns.duplicated()]

    # Replace NaN values

    df.fillna(0, inplace=True)

    df.replace([np.inf, -np.inf], 0, inplace=True)

    return df

# ============================================================
# Feature Engineering
# ============================================================

def engineer_environment_features(df):

    # --------------------------------------------------------
    # Individual Risk Scores
    # --------------------------------------------------------

    df["weather_risk"] = df["weather"].apply(weather_risk)

    df["road_quality_risk"] = df["road_quality"].apply(
        road_quality_risk
    )

    df["traffic_risk"] = df["traffic_level"].apply(
        traffic_risk
    )

    df["visibility_risk"] = df["visibility_m"].apply(
        visibility_risk
    )

    df["waterlogging_risk"] = df[
        "water_logging_area"
    ].apply(
        waterlogging_risk
    )

    df["blackspot_risk"] = df[
        "accident_blackspot"
    ].apply(
        blackspot_risk
    )

    df["construction_risk"] = df[
        "construction_zone"
    ].apply(
        construction_risk
    )

    df["school_zone_risk"] = df[
        "school_zone"
    ].apply(
        school_zone_risk
    )

    df["hospital_zone_risk"] = df[
        "hospital_zone"
    ].apply(
        hospital_zone_risk
    )

    df["aqi_risk"] = df["aqi"].apply(
        aqi_risk
    )

    df["wind_risk"] = df[
        "wind_speed_kmh"
    ].apply(
        wind_risk
    )

    # --------------------------------------------------------
    # Road Condition Metrics
    # --------------------------------------------------------

    df["road_damage_score"] = (

        df["pothole_count"] * 0.60 +

        df["curve_count"] * 0.25 +

        df["speed_breakers"] * 0.15

    )

    # --------------------------------------------------------
    # Weather Severity
    # --------------------------------------------------------

    df["weather_severity"] = (

        df["weather_risk"]

        +

        (df["humidity_percent"] / 100) * 2

        +

        (df["rainfall_mm"] / 50)

    )

    # --------------------------------------------------------
    # Traffic Severity
    # --------------------------------------------------------

    df["traffic_severity"] = (

        df["traffic_risk"]

        +

        df["visibility_risk"]

    )

    # --------------------------------------------------------
    # Environmental Hazard Score
    # --------------------------------------------------------

    df["environment_hazard_score"] = (

        df["weather_risk"]

        +

        df["road_quality_risk"]

        +

        df["visibility_risk"]

        +

        df["waterlogging_risk"]

        +

        df["blackspot_risk"]

        +

        df["construction_risk"]

    )

    # --------------------------------------------------------
    # Safety Infrastructure Score
    # --------------------------------------------------------

    df["safety_infrastructure_score"] = (

        df["school_zone_risk"]

        +

        df["hospital_zone_risk"]

    )

    # --------------------------------------------------------
    # Air & Wind Score
    # --------------------------------------------------------

    df["air_environment_score"] = (

        df["aqi_risk"]

        +

        df["wind_risk"]

    )

    # --------------------------------------------------------
    # Night Driving Flag
    # --------------------------------------------------------

    df["night_driving"] = np.where(

        df["time_of_day"] == "Night",

        1,

        0

    )

    # --------------------------------------------------------
    # Rain Flag
    # --------------------------------------------------------

    df["is_raining"] = np.where(

        df["weather"].isin(["Rainy", "Storm"]),

        1,

        0

    )

    # --------------------------------------------------------
    # Fog Flag
    # --------------------------------------------------------

    df["fog_flag"] = np.where(

        df["fog"] == "Yes",

        1,

        0

    )

    # --------------------------------------------------------
    # Water Logging Flag
    # --------------------------------------------------------

    df["water_logging_flag"] = np.where(

        df["water_logging_area"] == "Yes",

        1,

        0

    )

    # --------------------------------------------------------
    # Construction Flag
    # --------------------------------------------------------

    df["construction_flag"] = np.where(

        df["construction_zone"] == "Yes",

        1,

        0

    )

    # --------------------------------------------------------
    # High AQI Flag
    # --------------------------------------------------------

    df["poor_air_quality"] = np.where(

        df["aqi"] > 150,

        1,

        0

    )

    # --------------------------------------------------------
    # High Wind Flag
    # --------------------------------------------------------

    df["high_wind"] = np.where(

        df["wind_speed_kmh"] > 40,

        1,

        0

    )

    return df

# ============================================================
# Final Risk Score
# ============================================================

def calculate_final_environment_risk(df):

    risk_columns = [

        "weather_risk",

        "road_quality_risk",

        "traffic_risk",

        "visibility_risk",

        "waterlogging_risk",

        "blackspot_risk",

        "construction_risk",

        "school_zone_risk",

        "hospital_zone_risk",

        "aqi_risk",

        "wind_risk"

    ]

    # Raw Score

    df["environment_risk_score"] = df[risk_columns].sum(axis=1)

    # Normalize to 0-100

    max_score = len(risk_columns) * 10

    df["environment_risk_percentage"] = (
        df["environment_risk_score"] / max_score
    ) * 100

    df["environment_risk_percentage"] = (
        df["environment_risk_percentage"]
        .round(2)
    )

    # -------------------------------------------------------
    # Risk Level
    # -------------------------------------------------------

    def classify(score):

        if score <= 25:
            return "Low"

        elif score <= 50:
            return "Moderate"

        elif score <= 75:
            return "High"

        return "Critical"

    df["environment_risk_level"] = (
        df["environment_risk_percentage"]
        .apply(classify)
    )

    return df


# ============================================================
# Save Dataset
# ============================================================

def save_dataset(df):

    project_root = Path(__file__).resolve().parents[2]

    output_dir = (
        project_root /
        "data" /
        "processed"
    )

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_dir /
        "environment_features.csv"
    )

    df.to_csv(
        output_file,
        index=False
    )

    print("=" * 60)
    print("Environment Feature Engineering Completed")
    print("=" * 60)

    print(f"\nRows : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    print(f"\nSaved To : {output_file}")

    print("\nEnvironment Risk Distribution")

    print(
        df["environment_risk_level"]
        .value_counts()
    )

    print("\nSample")

    print(
        df[
            [
                "trip_id",
                "weather",
                "traffic_level",
                "road_quality",
                "environment_risk_percentage",
                "environment_risk_level"
            ]
        ].head()
    )


# ============================================================
# Main
# ============================================================

def main():

    print("=" * 60)
    print("Loading Environment Data")
    print("=" * 60)

    df = merge_environment_data()

    print("Merged Shape :", df.shape)

    print("\nEngineering Features...")

    df = engineer_environment_features(df)

    print("Calculating Overall Risk...")

    df = calculate_final_environment_risk(df)

    save_dataset(df)


if __name__ == "__main__":
    main()

    
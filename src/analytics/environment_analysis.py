from pathlib import Path
import json
import pandas as pd


# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PROCESSED_DATA = (
    PROJECT_ROOT /
    "data" /
    "processed" /
    "environment_features.csv"
)

OUTPUT_FOLDER = (
    PROJECT_ROOT /
    "data" /
    "analytics"
)

OUTPUT_FOLDER.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================================
# Load Dataset
# ==========================================================

def load_dataset():

    if not PROCESSED_DATA.exists():

        raise FileNotFoundError(
            "environment_features.csv not found.\n"
            "Run environment_feature_engineering.py first."
        )

    df = pd.read_csv(PROCESSED_DATA)

    print("=" * 60)
    print("Environment Dataset Loaded")
    print("=" * 60)

    print(f"Rows    : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    return df


# ==========================================================
# Save Helper
# ==========================================================

def save_csv(df, filename):

    output_path = OUTPUT_FOLDER / filename

    df.to_csv(
        output_path,
        index=False
    )

    print(f"Saved : {filename}")


# ==========================================================
# Save JSON Helper
# ==========================================================

def save_json(data, filename):

    output_path = OUTPUT_FOLDER / filename

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )

    print(f"Saved : {filename}")


# ==========================================================
# Dataset Overview
# ==========================================================

def dataset_overview(df):

    overview = {

        "total_records": int(len(df)),

        "total_columns": int(len(df.columns)),

        "columns": list(df.columns),

        "missing_values":

            df.isna()
            .sum()
            .to_dict(),

        "duplicate_rows":

            int(df.duplicated().sum())

    }

    save_json(
        overview,
        "dataset_overview.json"
    )

    return overview


# ==========================================================
# Basic Statistics
# ==========================================================

def basic_statistics(df):

    numeric_df = df.select_dtypes(
        include="number"
    )

    stats = numeric_df.describe()

    stats.to_csv(
        OUTPUT_FOLDER /
        "basic_statistics.csv"
    )

    print("Saved : basic_statistics.csv")

    return stats

# ==========================================================
# Area Risk Analysis
# ==========================================================

def area_risk_analysis(df):

    area_df = (
        df.groupby("area")
        .agg(
            average_risk=("environment_risk_percentage", "mean"),
            total_trips=("trip_id", "count"),
            average_aqi=("aqi", "mean"),
            average_temperature=("temperature_c", "mean")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        area_df,
        "area_risk_analysis.csv"
    )

    return area_df


# ==========================================================
# Weather Analysis
# ==========================================================

def weather_analysis(df):

    weather_df = (
        df.groupby("weather")
        .agg(
            trip_count=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="trip_count",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        weather_df,
        "weather_analysis.csv"
    )

    return weather_df


# ==========================================================
# Road Quality Analysis
# ==========================================================

def road_quality_analysis(df):

    road_df = (
        df.groupby("road_quality")
        .agg(
            trip_count=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        road_df,
        "road_quality_analysis.csv"
    )

    return road_df


# ==========================================================
# AQI Analysis
# ==========================================================

def aqi_analysis(df):

    aqi_df = (
        df.groupby("area")
        .agg(
            average_aqi=("aqi", "mean"),
            max_aqi=("aqi", "max"),
            min_aqi=("aqi", "min")
        )
        .round(2)
        .sort_values(
            by="average_aqi",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        aqi_df,
        "aqi_analysis.csv"
    )

    return aqi_df


# ==========================================================
# Traffic Analysis
# ==========================================================

def traffic_analysis(df):

    traffic_df = (
        df.groupby("traffic_level")
        .agg(
            trip_count=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        traffic_df,
        "traffic_analysis.csv"
    )

    return traffic_df

# ==========================================================
# Water Logging Analysis
# ==========================================================

def waterlogging_analysis(df):

    water_df = (
        df[df["water_logging_area"] == "Yes"]
        .groupby("area")
        .agg(
            waterlogged_trips=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="waterlogged_trips",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        water_df,
        "waterlogging_analysis.csv"
    )

    return water_df


# ==========================================================
# Accident Blackspot Analysis
# ==========================================================

def blackspot_analysis(df):

    blackspot_df = (
        df[df["accident_blackspot"] == "Yes"]
        .groupby("area")
        .agg(
            blackspot_trips=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="blackspot_trips",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        blackspot_df,
        "blackspot_analysis.csv"
    )

    return blackspot_df


# ==========================================================
# Risk Distribution
# ==========================================================

def risk_distribution(df):

    risk_df = (
        df["environment_risk_level"]
        .value_counts()
        .reset_index()
    )

    risk_df.columns = [
        "risk_level",
        "trip_count"
    ]

    save_csv(
        risk_df,
        "risk_distribution.csv"
    )

    return risk_df


# ==========================================================
# Time Analysis
# ==========================================================

def time_analysis(df):

    time_df = (
        df.groupby("time_of_day")
        .agg(
            average_risk=("environment_risk_percentage", "mean"),
            trip_count=("trip_id", "count")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        time_df,
        "time_analysis.csv"
    )

    return time_df


# ==========================================================
# Dangerous Roads
# ==========================================================

def dangerous_roads(df):

    road_df = (
        df.groupby("road_name")
        .agg(
            average_risk=("environment_risk_percentage", "mean"),
            trip_count=("trip_id", "count")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        road_df,
        "dangerous_roads.csv"
    )

    return road_df


# ==========================================================
# School Zone Analysis
# ==========================================================

def school_zone_analysis(df):

    school_df = (
        df[df["school_zone"] == "Yes"]
        .groupby("area")
        .agg(
            trips=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        school_df,
        "school_zone_analysis.csv"
    )

    return school_df


# ==========================================================
# Hospital Zone Analysis
# ==========================================================

def hospital_zone_analysis(df):

    hospital_df = (
        df[df["hospital_zone"] == "Yes"]
        .groupby("area")
        .agg(
            trips=("trip_id", "count"),
            average_risk=("environment_risk_percentage", "mean")
        )
        .round(2)
        .sort_values(
            by="average_risk",
            ascending=False
        )
        .reset_index()
    )

    save_csv(
        hospital_df,
        "hospital_zone_analysis.csv"
    )

    return hospital_df

# ==========================================================
# Dashboard Summary
# ==========================================================

def dashboard_summary(df):

    summary = {

        "total_trips": int(len(df)),

        "average_environment_risk": round(
            df["environment_risk_percentage"].mean(),
            2
        ),

        "maximum_environment_risk": round(
            df["environment_risk_percentage"].max(),
            2
        ),

        "minimum_environment_risk": round(
            df["environment_risk_percentage"].min(),
            2
        ),

        "high_risk_trips": int(
            len(
                df[
                    df["environment_risk_level"].isin(
                        ["High", "Critical"]
                    )
                ]
            )
        ),

        "low_risk_trips": int(
            len(
                df[
                    df["environment_risk_level"] == "Low"
                ]
            )
        ),

        "critical_trips": int(
            len(
                df[
                    df["environment_risk_level"] == "Critical"
                ]
            )
        ),

        "average_aqi": round(
            df["aqi"].mean(),
            2
        ),

        "average_temperature": round(
            df["temperature_c"].mean(),
            2
        ),

        "average_visibility": round(
            df["visibility_m"].mean(),
            2
        ),

        "waterlogged_trips": int(
            len(
                df[
                    df["water_logging_area"] == "Yes"
                ]
            )
        ),

        "blackspot_trips": int(
            len(
                df[
                    df["accident_blackspot"] == "Yes"
                ]
            )
        ),

        "construction_zone_trips": int(
            len(
                df[
                    df["construction_zone"] == "Yes"
                ]
            )
        ),

        "total_areas": int(
            df["area"].nunique()
        ),

        "total_roads": int(
            df["road_name"].nunique()
        )

    }

    save_json(
        summary,
        "dashboard_summary.json"
    )

    return summary


# ==========================================================
# Run Complete Analytics
# ==========================================================

def run_all_analytics(df):

    print("\nRunning Analytics...\n")

    dataset_overview(df)

    basic_statistics(df)

    area_risk_analysis(df)

    weather_analysis(df)

    road_quality_analysis(df)

    aqi_analysis(df)

    traffic_analysis(df)

    waterlogging_analysis(df)

    blackspot_analysis(df)

    risk_distribution(df)

    time_analysis(df)

    dangerous_roads(df)

    school_zone_analysis(df)

    hospital_zone_analysis(df)

    dashboard_summary(df)

    print("\nAll analytics generated successfully.")


# ==========================================================
# Main
# ==========================================================

def main():

    print("=" * 60)
    print("Environment Analytics Engine")
    print("=" * 60)

    df = load_dataset()

    run_all_analytics(df)

    print("\nAnalytics Folder")

    print(OUTPUT_FOLDER)

    print("\nEnvironment Analytics Completed Successfully")


if __name__ == "__main__":
    main()
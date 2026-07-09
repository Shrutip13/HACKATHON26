from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    project_root /
    "data" /
    "processed" /
    "driver_dataset_labeled.csv"
)

summary = (
    df.groupby("driver_id")
      .agg(
          persona=("persona","first"),

          trips=("trip_id","count"),

          avg_risk=("risk_score","mean"),

          max_risk=("risk_score","max"),

          avg_speed=("average_speed","mean"),

          harsh_brakes=("harsh_brake_count","sum"),

          harsh_acceleration=("harsh_acceleration_count","sum"),

          speeding=("speeding_events","sum"),

          distraction=("distraction_events","sum"),

          lane_departures=("lane_departure_count","sum"),

          following_distance=("following_distance_violations","sum")
      )
      .reset_index()
)

summary["safety_score"] = (
    100 - summary["avg_risk"]
).clip(lower=0)

print(summary.head())

summary.to_csv(
    project_root /
    "outputs" /
    "driver_summary.csv",
    index=False
)

print("\nDriver Summary Generated.")
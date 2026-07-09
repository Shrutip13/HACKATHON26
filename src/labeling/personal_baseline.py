from pathlib import Path
import pandas as pd


def generate_personal_baseline(df):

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

    baseline = (
        df.groupby("driver_id")[features]
        .mean()
        .reset_index()
    )

    return baseline


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    df = pd.read_csv(
        project_root /
        "data" /
        "processed" /
        "driver_dataset.csv"
    )

    baseline = generate_personal_baseline(df)

    output_dir = project_root / "data" / "processed"

    baseline.to_csv(
        output_dir / "personal_baseline.csv",
        index=False
    )

    print(baseline.head())

    print("\nCreated Personal Baseline")
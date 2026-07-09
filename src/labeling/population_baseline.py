from pathlib import Path
import pandas as pd


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    df = pd.read_csv(
        project_root /
        "data" /
        "processed" /
        "driver_dataset.csv"
    )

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

    population = df[features].mean()

    print("\nPopulation Baseline\n")

    print(population)

    population.to_csv(
        project_root /
        "data" /
        "processed" /
        "population_baseline.csv"
    )
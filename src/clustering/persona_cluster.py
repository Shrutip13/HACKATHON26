from pathlib import Path

import joblib
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


project_root = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    project_root /
    "data" /
    "processed" /
    "driver_dataset_labeled.csv"
)

# -----------------------
# Features for clustering
# -----------------------

features = [

    "harsh_brake_count",

    "harsh_acceleration_count",

    "speeding_events",

    "lane_departure_count",

    "distraction_events",

    "following_distance_violations",

    "steering_variance",

    "throttle_variance",

    "context_severity",

    "risk_score"

]

X = df[features]

# -----------------------
# Scale
# -----------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# -----------------------
# KMeans
# -----------------------

kmeans = KMeans(

    n_clusters=5,

    random_state=42,

    n_init=10

)

df["cluster"] = kmeans.fit_predict(X_scaled)

# -----------------------
# Cluster Summary
# -----------------------

summary = (

    df.groupby("cluster")[features]

    .mean()

    .round(2)

)

print("\nCluster Summary\n")

print(summary)

# -----------------------
# Compare Personas
# -----------------------

print("\nOriginal Persona Distribution\n")

print(

    pd.crosstab(

        df["cluster"],

        df["persona"]

    )

)

# -----------------------
# Save
# -----------------------

output_dir = project_root / "outputs"

output_dir.mkdir(exist_ok=True)

df.to_csv(

    output_dir /

    "driver_clusters.csv",

    index=False

)

joblib.dump(

    kmeans,

    project_root /

    "models" /

    "kmeans.pkl"

)

joblib.dump(

    scaler,

    project_root /

    "models" /

    "cluster_scaler.pkl"

)

print("\nClusters saved successfully.")
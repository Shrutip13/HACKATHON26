from pathlib import Path

import joblib
import pandas as pd
import shap

# -----------------------------
# Load model
# -----------------------------

project_root = Path(__file__).resolve().parents[2]

model = joblib.load(
    project_root / "models" / "risk_model.pkl"
)

columns = joblib.load(
    project_root / "models" / "model_columns.pkl"
)

# -----------------------------
# Load dataset
# -----------------------------

df = pd.read_csv(
    project_root /
    "data" /
    "processed" /
    "driver_dataset_labeled.csv"
)

DROP_COLUMNS = [

    "driver_id",

    "trip_id",

    "persona",

    "vehicle_type",

    "risk_score"

]

X = df.drop(columns=DROP_COLUMNS)

X = pd.get_dummies(X)

X = X.reindex(columns=columns, fill_value=0)

# -----------------------------
# SHAP
# -----------------------------

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X)

# -----------------------------
# Feature -> Human Text
# -----------------------------

feature_map = {

    "speeding_events":
        "Frequent Speeding",

    "harsh_brake_count":
        "Harsh Braking",

    "harsh_acceleration_count":
        "Aggressive Acceleration",

    "lane_departure_count":
        "Lane Departure",

    "following_distance_violations":
        "Unsafe Following Distance",

    "distraction_events":
        "Driver Distraction",

    "context_severity":
        "Challenging Driving Conditions",

    "steering_variance":
        "Unstable Steering",

    "throttle_variance":
        "Aggressive Throttle Control"

}


chains = []

# -----------------------------
# Build chain for every trip
# -----------------------------

for i in range(len(df)):

    explanation = pd.DataFrame({

        "feature": X.columns,

        "shap": shap_values[i]

    })

    explanation["abs"] = explanation["shap"].abs()

    explanation = explanation.sort_values(

        "abs",

        ascending=False

    )

    chain = []

    for feature in explanation["feature"]:

        base = feature.split("_baseline")[0]

        if base in feature_map:

            text = feature_map[base]

            if text not in chain:

                chain.append(text)

        if len(chain) == 5:

            break

    chains.append(" → ".join(chain))

df["event_chain"] = chains

# -----------------------------
# Save
# -----------------------------

output_dir = project_root / "outputs"

output_dir.mkdir(exist_ok=True)

df.to_csv(

    output_dir /

    "driver_event_chains.csv",

    index=False

)

print(

    df[

        [

            "driver_id",

            "trip_id",

            "risk_score",

            "event_chain"

        ]

    ].head(10)

)

print("\nGenerated SHAP-driven causal chains.")
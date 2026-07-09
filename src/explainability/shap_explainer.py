from pathlib import Path
import joblib
import pandas as pd
import shap

# -----------------------------
# Load Project Files
# -----------------------------

project_root = Path(__file__).resolve().parents[2]

model = joblib.load(
    project_root / "models" / "risk_model.pkl"
)

model_columns = joblib.load(
    project_root / "models" / "model_columns.pkl"
)

df = pd.read_csv(
    project_root /
    "data" /
    "processed" /
    "driver_dataset_labeled.csv"
)

# -----------------------------
# Prepare Features
# -----------------------------

DROP_COLUMNS = [
    "driver_id",
    "trip_id",
    "persona",
    "vehicle_type",
    "risk_score"
]

X = df.drop(columns=DROP_COLUMNS)

X = pd.get_dummies(X)

X = X.reindex(columns=model_columns, fill_value=0)

# -----------------------------
# SHAP
# -----------------------------

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X)

trip_number = 0

print("\nTrip\n")

print(df.iloc[trip_number][["driver_id","trip_id","risk_score"]])

print("\nTop Risk Factors\n")

importance = pd.DataFrame({

    "Feature": X.columns,

    "SHAP": shap_values[trip_number]

})

importance["ABS"] = importance["SHAP"].abs()

importance = importance.sort_values(
    "ABS",
    ascending=False
)

print(
    importance[
        ["Feature","SHAP"]
    ].head(10)
)
from pathlib import Path
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from xgboost import XGBRegressor


project_root = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    project_root /
    "data" /
    "processed" /
    "driver_dataset_labeled.csv"
)

# ---------------------------------------
# Features
# ---------------------------------------

DROP_COLUMNS = [

    "driver_id",
    "trip_id",
    "persona",
    "vehicle_type",
    "risk_score"

]

X = df.drop(columns=DROP_COLUMNS)

# Convert categorical columns

X = pd.get_dummies(X)

y = df["risk_score"]

# ---------------------------------------
# Train Test Split
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42

)

# ---------------------------------------
# Model
# ---------------------------------------

model = XGBRegressor(

    n_estimators=300,

    learning_rate=0.05,

    max_depth=6,

    subsample=0.8,

    colsample_bytree=0.8,

    random_state=42

)

model.fit(

    X_train,

    y_train

)

# ---------------------------------------
# Prediction
# ---------------------------------------

pred = model.predict(X_test)

print("\nEvaluation\n")

print("MAE :", round(mean_absolute_error(y_test, pred), 2))

print("RMSE:", round(mean_squared_error(y_test, pred) ** 0.5, 2))

print("R2  :", round(r2_score(y_test, pred), 3))

# ---------------------------------------
# Save Model
# ---------------------------------------

output_dir = project_root / "models"

output_dir.mkdir(exist_ok=True)

joblib.dump(

    model,

    output_dir / "risk_model.pkl"

)

joblib.dump(

    X.columns,

    output_dir / "model_columns.pkl"

)

print("\nModel Saved Successfully.")
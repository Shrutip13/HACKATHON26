import random
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

PERSONAS = [
    "Safe",
    "Average",
    "Aggressive",
    "Distracted",
    "Fatigued"
]

VEHICLES = [
    "Sedan",
    "SUV",
    "Hatchback",
    "Truck"
]


def generate_drivers(num_drivers=50):

    drivers = []

    for driver_id in range(1, num_drivers + 1):

        age = random.randint(20, 65)

        experience = max(
            1,
            age - random.randint(18, 24)
        )

        persona = random.choices(
            PERSONAS,
            weights=[25, 35, 15, 15, 10]
        )[0]

        vehicle = random.choice(VEHICLES)

        drivers.append({

            "driver_id": driver_id,

            "age": age,

            "driving_experience_years": experience,

            "vehicle_type": vehicle,

            "persona": persona

        })

    return pd.DataFrame(drivers)


if __name__ == "__main__":

    df = generate_drivers()

    project_root = Path(__file__).resolve().parents[2]

    output_dir = project_root / "data" / "synthetic"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "drivers.csv"

    df.to_csv(output_file, index=False)

    print(df.head())

    print(f"\nSaved to:\n{output_file}")
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("leclerc_2024.csv")

# Features
X = df[
    [
        "GridPosition",
        "AverageLapTime",
        "FastestLapTime",
        "LapsCompleted"
    ]
]

# Target
y = df["FinishPosition"]

# ==========================
# Train/Test Split
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ==========================
# Train Model
# ==========================

model = LinearRegression()

model.fit(X_train, y_train)

# ==========================
# Predictions
# ==========================

predictions = model.predict(X_test)

# ==========================
# Evaluation
# ==========================

print("\n========== MODEL EVALUATION ==========\n")

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": predictions.round(2)
})

print(results)

print("\nMean Absolute Error:")
print(mean_absolute_error(y_test, predictions))

print("\nMean Squared Error:")
print(mean_squared_error(y_test, predictions))

print("\nR² Score:")
print(r2_score(y_test, predictions))

# ==========================
# Example Prediction
# ==========================

new_race = pd.DataFrame({
    "GridPosition": [4],
    "AverageLapTime": [92.5],
    "FastestLapTime": [91.2],
    "LapsCompleted": [58]
})

prediction = model.predict(new_race)

print("\n=============================")
print("Example Prediction")
print("=============================")
print(f"Starting Position : P4")
print(f"Predicted Finish  : P{prediction[0]:.2f}")

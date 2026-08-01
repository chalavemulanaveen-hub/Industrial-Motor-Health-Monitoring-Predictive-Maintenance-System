import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder



# Load dataset

data = pd.read_csv(
    "dataset/motor_data.csv"
)



# Input features

X = data[
[
"voltage",
"current",
"temperature",
"vibration",
"rpm",
"power",
"efficiency"
]
]



# Output

y = data["health"]



# Encode output labels

encoder = LabelEncoder()

y_encoded = encoder.fit_transform(y)



# Train model

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


model.fit(
    X,
    y_encoded
)



# Save model

joblib.dump(
    model,
    "models/motor_model.pkl"
)



joblib.dump(
    encoder,
    "models/encoder.pkl"
)



print("MODEL CREATED SUCCESSFULLY")
print("Files saved inside models folder")
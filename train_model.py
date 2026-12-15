import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib


data = {
    "packet_size": [
        500, 520, 480, 510, 530,
        495, 505, 515, 490, 525,
        5000, 7000, 9000, 12000, 15000
    ],
    "duration": [
        2.1, 2.3, 1.9, 2.0, 2.2,
        2.1, 2.4, 2.0, 1.8, 2.2,
        20.0, 30.0, 45.0, 60.0, 80.0
    ],
    "bytes_sent": [
        1000, 1100, 950, 1050, 1150,
        980, 1020, 1080, 990, 1120,
        15000, 25000, 40000, 60000, 80000
    ],
    "bytes_received": [
        1200, 1250, 1150, 1300, 1280,
        1190, 1230, 1270, 1180, 1260,
        20000, 35000, 50000, 70000, 100000
    ]
}


df = pd.DataFrame(data)

print("Training data:")
print(df)


model = IsolationForest(
    contamination=0.2,
    random_state=42
)

model.fit(df)

joblib.dump(model, "ml/anomaly_model.pkl")

print("\nModel trained successfully!")
print("Saved as ml/anomaly_model.pkl")

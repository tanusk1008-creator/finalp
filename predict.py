import joblib
import pandas as pd

# Load trained model
model = joblib.load("ml/anomaly_model.pkl")


# Test traffic
traffic = pd.DataFrame([{
    "packet_size": 5000,
    "duration": 20.0,
    "bytes_sent": 15000,
    "bytes_received": 20000
}])


# Make prediction
prediction = model.predict(traffic)[0]

if prediction == 1:
    print("Traffic Status: NORMAL")
else:
    print("Traffic Status: ANOMALY")

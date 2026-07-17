import pickle
import numpy as np

# Load model
with open("diabetes_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)

# Load scaler
with open("scalers.pkl", "rb") as scaler_file:
    scaler = pickle.load(scaler_file)

def predict_diabetes(features):
    input_data = np.array(features).reshape(1, -1)
    scaled_data = scaler.transform(input_data)

    prediction = model.predict(scaled_data)[0]
    probability = model.predict_proba(scaled_data)[0][1]

    return prediction, probability
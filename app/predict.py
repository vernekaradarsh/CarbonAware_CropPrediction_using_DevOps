import joblib
import pandas as pd
import os

# Path to the 'Brain' we saved in Step 8
MODEL_PATH = "/app/results/crop_model.pkl"

def get_farmer_input():
    print("\n--- EcoAgri: Farmer Decision Support System ---")
    print("Please enter the soil details for your farm:")
    
    try:
        n = float(input("Nitrogen (N): "))
        p = float(input("Phosphorus (P): "))
        k = float(input("Potassium (K): "))
        temp = float(input("Temperature (°C): "))
        hum = float(input("Humidity (%): "))
        ph = float(input("Soil pH: "))
        rain = float(input("Rainfall (mm): "))

        # Create a DataFrame for the model (must match training features)
        data = pd.DataFrame([[n, p, k, temp, hum, ph, rain]], 
                            columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
        return data
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return None

def predict_crop():
    if not os.path.exists(MODEL_PATH):
        print(f"Error: Model not found at {MODEL_PATH}. Please run the scheduler first!")
        return

    # Load the persistent model
    model = joblib.load(MODEL_PATH)
    
    # Get data from the farmer
    farmer_data = get_farmer_input()
    
    if farmer_data is not None:
        prediction = model.predict(farmer_data)
        print(f"\nRECOMMENDED CROP: **{prediction[0].upper()}**")
        print("----------------------------------------------")

if __name__ == "__main__":
    predict_crop()

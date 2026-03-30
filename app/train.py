import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

# Updated paths for Input vs Output
INPUT_PATH = "/app/data/crop_data.csv"
OUTPUT_PATH = "/app/results/crop_model.pkl"

def train_model():
    print("--- Step 3: Starting AI Training Service ---")

    if not os.path.exists(INPUT_PATH):
        print(f"Error: Dataset not found at {INPUT_PATH}")
        return

    df = pd.read_csv(INPUT_PATH)
    print(f"Dataset Loaded: {len(df)} rows found.")

    X = df.drop('label', axis=1)
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Training the Random Forest model (generating CPU spike for Kepler)...")
    model = RandomForestClassifier(n_estimators=2500, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    print(f"Training Complete! Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")

    # Save to the results folder
    joblib.dump(model, OUTPUT_PATH)
    print(f"Model saved successfully to {OUTPUT_PATH}")

if __name__ == "__main__":
    train_model()

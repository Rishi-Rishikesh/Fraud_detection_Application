import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import os

def create_sample_data():
    n_samples = 10000
    np.random.seed(42)
    
    data = pd.DataFrame({
        'transaction_amount': np.random.lognormal(mean=5, sigma=2, size=n_samples),
        'account_balance': np.random.lognormal(mean=7, sigma=2, size=n_samples),
        'risk_score': np.random.uniform(0, 100, n_samples),
        'is_weekend': np.random.choice([0, 1], size=n_samples),
        'transaction_time': np.random.randint(0, 24, n_samples),
        'device_type': np.random.choice([0, 1, 2], size=n_samples),
        'location_match': np.random.choice([0, 1], size=n_samples),
        'is_fraud': np.random.choice([0, 1], size=n_samples, p=[0.95, 0.05])
    })
    
    return data

def train_and_save_model():
    print("Creating sample data...")
    data = create_sample_data()
    
    # Split features and target
    X = data.drop('is_fraud', axis=1)
    y = data['is_fraud']
    
    print("Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print("Scaling features...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print("Training model...")
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    
    model.fit(X_train_scaled, y_train)
    
    # Create model directory if it doesn't exist
    os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
    
    # Save model and scaler
    print("Saving model and scaler...")
    joblib.dump(model, 'fraud_model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    
    # Print model performance
    train_score = model.score(X_train_scaled, y_train)
    test_score = model.score(X_test_scaled, y_test)
    
    print(f"Train accuracy: {train_score:.4f}")
    print(f"Test accuracy: {test_score:.4f}")
    
    return model, scaler

if __name__ == "__main__":
    train_and_save_model()
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def preprocess_transaction(data: pd.DataFrame) -> pd.DataFrame:
    """Preprocess transaction data for model input"""
    
    # Convert categorical variables
    data['device_type'] = pd.Categorical(data['device_type']).codes
    
    # Extract hour from transaction time
    if 'transaction_time' in data.columns:
        data['transaction_time'] = pd.to_datetime(data['transaction_time']).dt.hour
    
    # Convert boolean to integer
    bool_columns = ['is_weekend', 'location_match']
    for col in bool_columns:
        if col in data.columns:
            data[col] = data[col].astype(int)
    
    # Scale numerical features
    scaler = StandardScaler()
    numeric_cols = ['transaction_amount', 'account_balance', 'risk_score']
    data[numeric_cols] = scaler.fit_transform(data[numeric_cols])
    
    return data
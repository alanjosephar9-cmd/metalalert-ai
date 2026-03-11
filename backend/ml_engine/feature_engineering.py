import pandas as pd
import numpy as np

def generate_features(historical_data: list):
    """
    Takes a list of dictionaries representing historical PriceData.
    Returns a Pandas DataFrame with engineered features needed for the ML model.
    """
    if not historical_data:
        return pd.DataFrame()
        
    df = pd.DataFrame(historical_data)
    
    # Ensure sorted by timestamp
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp').reset_index(drop=True)
    
    # Calculate price changes (returns)
    df['gold_price_change'] = df['gold_price'].pct_change() * 100
    df['silver_price_change'] = df['silver_price'].pct_change() * 100
    
    # Moving Averages (assuming data entries are e.g., daily or hourly)
    # Using small windows here for demonstration
    df['gold_ma_5'] = df['gold_price'].rolling(window=5, min_periods=1).mean()
    df['gold_ma_20'] = df['gold_price'].rolling(window=20, min_periods=1).mean()
    
    # Volatility (Rolling standard deviation of returns)
    df['gold_volatility'] = df['gold_price_change'].rolling(window=5, min_periods=1).std().fillna(0)
    
    # Fill any remaining NaNs (e.g., first row pct_change)
    df = df.fillna(0)
    
    return df

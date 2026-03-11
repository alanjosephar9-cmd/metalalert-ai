import random

def predict_fluctuations(price_history):
    # Dummy prediction logic
    # In real world, use Prophet or LSTM
    predicted_change = random.uniform(-2.0, 2.0)
    
    trend = "stable"
    if predicted_change > 1.0:
        trend = "up"
    elif predicted_change < -1.0:
        trend = "down"
        
    return {
        "trend": trend,
        "predicted_change_percent": round(predicted_change, 2)
    }

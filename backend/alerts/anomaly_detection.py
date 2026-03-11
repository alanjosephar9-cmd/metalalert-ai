def detect_anomalies(latest_price: dict, previous_price: dict) -> list:
    """
    Compares the latest fetched price against the most recent history 
    to detect sudden spikes or crashes > 1.5%.
    
    Returns a list of alert dictionaries if anomalies are found.
    """
    alerts = []
    
    if not previous_price or not latest_price:
        return alerts
        
    try:
        gold_now = float(latest_price.get('gold', 0))
        gold_prev = float(previous_price.get('gold_price', gold_now))
        
        silver_now = float(latest_price.get('silver', 0))
        silver_prev = float(previous_price.get('silver_price', silver_now))
        
        # Calculate percentage change
        if gold_prev > 0:
            gold_pct = ((gold_now - gold_prev) / gold_prev) * 100
            if abs(gold_pct) >= 1.5:
                direction = "SPIKE" if gold_pct > 0 else "CRASH"
                alerts.append({
                    "type": "PRICE_ANOMALY",
                    "metal": "Gold",
                    "message": f"Sudden {direction} detected! Gold moved {gold_pct:.2f}% to ${gold_now} per Sovereign."
                })
                
        if silver_prev > 0:
            silver_pct = ((silver_now - silver_prev) / silver_prev) * 100
            if abs(silver_pct) >= 2.0: # Allow slightly higher volatility for silver before alerting
                direction = "SPIKE" if silver_pct > 0 else "CRASH"
                alerts.append({
                    "type": "PRICE_ANOMALY",
                    "metal": "Silver",
                    "message": f"Sudden {direction} detected! Silver moved {silver_pct:.2f}% to ${silver_now} per Sovereign."
                })
                
    except Exception as e:
        print(f"Error in anomaly detection: {e}")
        
    return alerts

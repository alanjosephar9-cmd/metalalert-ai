import datetime
from database import get_db_connection
from data_collectors.gold_api import fetch_gold_silver_prices
from data_collectors.dxy_api import fetch_dxy_index
from data_collectors.oil_api import fetch_oil_price
from data_collectors.macro_api import fetch_macro_indicators
from data_collectors.news_collector import fetch_financial_news
from ml_engine.sentiment_analysis import calculate_average_sentiment
from ml_engine.feature_engineering import generate_features
from ml_engine.prediction_engine import run_prediction_model
from alerts.anomaly_detection import detect_anomalies
from services.telegram_service import send_telegram_alert, format_prediction_alert
import os

# In-memory "database" to hold last ~50 records for feature engineering
# In a real production system, you'd fetch the last N rows from the DB,
# but for simplicity/speed here we just build it up in memory over time.
feature_history = [] 

def run_market_pipeline():
    """
    Main orchestration function scheduled to run every 5 minutes.
    """
    print("\n[PIPELINE] Starting Market Data Pipeline...")
    
    # 1. Fetch raw data
    prices = fetch_gold_silver_prices()
    dxy = fetch_dxy_index()
    oil = fetch_oil_price()
    macro = fetch_macro_indicators()
    news = fetch_financial_news()
    
    # 2. Process sentiment
    sentiment_score = calculate_average_sentiment(news)
    
    # Compile the full PriceData record
    now = datetime.datetime.now().isoformat()
    record = {
        "timestamp": now,
        "gold_price": prices["gold"],
        "silver_price": prices["silver"],
        "dxy_index": dxy,
        "oil_price": oil,
        "interest_rate": macro["interest_rate"],
        "inflation_cpi": macro["inflation_cpi"],
        "news_sentiment_score": sentiment_score
    }
    
    # Check for price anomalies before saving
    previous_record = feature_history[-1] if feature_history else record
    anomalies = detect_anomalies(prices, previous_record)
    
    feature_history.append(record)
    if len(feature_history) > 100:
        feature_history.pop(0)

    # 3. Store in SQLite PriceData
    try:
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO PriceData (gold_price, silver_price, dxy_index, oil_price, interest_rate, inflation_cpi, news_sentiment_score, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (record["gold_price"], record["silver_price"], record["dxy_index"], record["oil_price"], record["interest_rate"], record["inflation_cpi"], record["news_sentiment_score"], record["timestamp"]))
        conn.commit()
        conn.close()
        print("[PIPELINE] Saved PriceData to DB.")
    except Exception as e:
        print(f"[PIPELINE] Error saving PriceData: {e}")

    # 4. Feature Engineering
    features_df = generate_features(feature_history)
    
    # 5. ML Prediction
    if len(feature_history) >= 2: # Need at least 2 rows for pct_change to not be purely NaN
        prediction = run_prediction_model(features_df)
        pred_record = {
            "timestamp": now,
            "predicted_gold_price": prediction["predicted_gold_price"],
            "predicted_silver_price": prediction["predicted_silver_price"],
            "trend_prediction": prediction["trend_prediction"],
            "confidence_score": prediction["confidence_score"]
        }
        
        # Store Prediction
        try:
            conn = get_db_connection()
            conn.execute('''
                INSERT INTO Predictions (predicted_gold_price, predicted_silver_price, trend_prediction, confidence_score, timestamp)
                VALUES (?, ?, ?, ?, ?)
            ''', (pred_record["predicted_gold_price"], pred_record["predicted_silver_price"], pred_record["trend_prediction"], pred_record["confidence_score"], pred_record["timestamp"]))
            conn.commit()
            conn.close()
            print("[PIPELINE] Saved ML Prediction to DB.")
        except Exception as e:
            print(f"[PIPELINE] Error saving Prediction: {e}")
            
        # 6. Check for AI Alerts (if high confidence)
        if prediction["confidence_score"] > 85.0 and prediction["trend_prediction"] in ["UP", "DOWN"]:
            # Format high-confidence alert
            indicators = [
                f"DXY Index is at {dxy}",
                f"Crude Oil at ${oil}",
                f"Sentiment Score: {sentiment_score}"
            ]
            msg = format_prediction_alert("Gold", prices["gold"], prediction, indicators)
            anomalies.append({
                "type": "AI_PREDICTION",
                "message": msg
            })
            
    # 7. Send Alerts (Telegram Only for now)
    for alert in anomalies:
        try:
            print(f"[ALERT TRIGGERED]: Preparing to dispatch Telegram notification.")
            send_telegram_alert(alert["message"])
        except Exception as e:
            pass

    print("[PIPELINE] Finished successfully.\n")

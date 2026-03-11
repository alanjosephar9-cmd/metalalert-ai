import os
import requests

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def send_telegram_alert(message: str):
    """
    Sends an alert message to a specific Telegram chat using the Telegram Bot API.
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print(f"Mock Telegram Alert intended for {TELEGRAM_CHAT_ID}:\n{message}")
        return True
        
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        res = requests.post(url, json=payload, timeout=10)
        res.raise_for_status()
        print(f"Telegram alert sent successfully.")
        return True
    except Exception as e:
        print(f"Failed to send Telegram alert: {e}")
        return False

def format_prediction_alert(metal: str, current_price: float, prediction: dict, indicators: list) -> str:
    """
    Formats a comprehensive Telegram alert containing AI predictions and market indicators.
    """
    trend = prediction.get('trend_prediction', 'STABLE')
    confidence = prediction.get('confidence_score', 0)
    
    if trend == 'UP':
        trend_text = "High probability of price increase within the next few hours."
    elif trend == 'DOWN':
        trend_text = "High probability of price decrease within the next few hours."
    else:
        trend_text = "Market is expected to remain stable."
        
    indicator_text = "\n".join(indicators) if indicators else "No significant indicators."
    
    msg = f"""*{metal} Market Alert*

Current Price: ${current_price:.2f} (Per 1 Sovereign)

*AI Prediction:*
{trend_text}
Confidence: {confidence}%

*Indicators:*
{indicator_text}
"""
    return msg

import os
import requests
import json

WHATSAPP_CLOUD_TOKEN = os.environ.get("WHATSAPP_CLOUD_TOKEN")
WHATSAPP_PHONE_NUMBER_ID = os.environ.get("WHATSAPP_PHONE_NUMBER_ID")

def send_whatsapp_alert(to_number: str, message: str):
    """
    Sends an alert message using the official WhatsApp Cloud API (Meta Graph API).
    """
    if not WHATSAPP_CLOUD_TOKEN or not WHATSAPP_PHONE_NUMBER_ID or not to_number:
        print(f"Mock WhatsApp Alert intended for {to_number}:\n{message}")
        return True
        
    url = f"https://graph.facebook.com/v17.0/{WHATSAPP_PHONE_NUMBER_ID}/messages"
    
    headers = {
        "Authorization": f"Bearer {WHATSAPP_CLOUD_TOKEN}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to_number,
        "type": "text",
        "text": {
            "preview_url": False,
            "body": message
        }
    }
    
    try:
        res = requests.post(url, headers=headers, json=payload, timeout=10)
        res.raise_for_status()
        print(f"WhatsApp alert sent successfully via Cloud API.")
        return True
    except Exception as e:
        print(f"Failed to send WhatsApp alert: {e}")
        # Print the detailed error from Meta if available
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response details: {e.response.text}")
        return False

def format_prediction_alert(metal: str, current_price: float, prediction: dict, indicators: list) -> str:
    """
    Formats a comprehensive WhatsApp alert containing AI predictions and market indicators.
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

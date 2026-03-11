from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database import get_db_connection

router = APIRouter()

class AlertSettings(BaseModel):
    user_id: str
    whatsapp_number: str
    gold_alert: bool
    silver_alert: bool
    prediction_alert: bool

@router.get("/settings/{user_id}")
def get_alert_settings(user_id: str):
    # Currently returning a static default as we haven't implemented a Users/Settings table yet
    return {
        "user_id": user_id,
        "whatsapp_number": "+1234567890",
        "gold_alert": True,
        "silver_alert": True,
        "prediction_alert": False
    }

@router.post("/settings")
def update_alert_settings(settings: AlertSettings):
    return {"message": "Settings updated."}

@router.get("/history/{user_id}")
def get_alert_history(user_id: str):
    try:
        conn = get_db_connection()
        rows = conn.execute('SELECT * FROM Alerts ORDER BY timestamp DESC LIMIT 20').fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

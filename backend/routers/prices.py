from fastapi import APIRouter, HTTPException
from services.price_service import fetch_live_prices
from database import get_db_connection

router = APIRouter()

@router.get("/live")
def get_live_prices():
    try:
        return fetch_live_prices()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
def get_price_history():
    try:
        conn = get_db_connection()
        # Fetch last 30 records
        rows = conn.execute('SELECT * FROM PriceData ORDER BY timestamp DESC LIMIT 30').fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/predictions")
def get_ai_predictions():
    try:
        conn = get_db_connection()
        # Fetch the latest prediction
        row = conn.execute('SELECT * FROM Predictions ORDER BY timestamp DESC LIMIT 1').fetchone()
        conn.close()
        if row:
            return dict(row)
        return {"message": "No predictions found yet."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

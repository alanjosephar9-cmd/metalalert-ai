from apscheduler.schedulers.background import BackgroundScheduler
import logging
import datetime
from jobs.market_pipeline import run_market_pipeline

scheduler = BackgroundScheduler()
logger = logging.getLogger(__name__)

def market_job():
    """
    Wrapper for the V2 Market Pipeline that fetches prices,
    macros, performs ML predictions, and handles alerts.
    """
    logger.info(f"Triggering Market Pipeline V2 at {datetime.datetime.now()}")
    try:
        run_market_pipeline()
    except Exception as e:
        logger.error(f"Market pipeline failed: {e}")

def start_scheduler():
    # Run the comprehensive pipeline every 5 minutes
    scheduler.add_job(market_job, 'interval', minutes=5)
    scheduler.start()
    logger.info("V2 Background Scheduler started.")


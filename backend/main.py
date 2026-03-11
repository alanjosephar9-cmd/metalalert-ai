from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import users, prices, alerts
from scheduler import start_scheduler

app = FastAPI(title="MetalAlert AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(prices.router, prefix="/api/prices", tags=["Prices"])
app.include_router(alerts.router, prefix="/api/alerts", tags=["Alerts"])

@app.on_event("startup")
def startup_event():
    start_scheduler()

@app.get("/")
def read_root():
    return {"message": "Welcome to MetalAlert AI API"}

@app.post("/api/admin/trigger-pipeline")
def trigger_pipeline():
    from jobs.market_pipeline import run_market_pipeline
    run_market_pipeline()
    return {"message": "Pipeline triggered successfully."}

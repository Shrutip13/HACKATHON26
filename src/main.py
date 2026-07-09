from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.environment_api import router as environment_router

app = FastAPI(
    title="Driver Risk Intelligence Platform",
    description="AI Powered Driver Risk & Environment Monitoring System",
    version="1.0.0"
)

# ---------------------------------------------------
# CORS
# ---------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change later for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------
# Root Endpoint
# ---------------------------------------------------

@app.get("/")
def root():
    return {
        "message": "Driver Risk Intelligence Platform API",
        "status": "Running",
        "version": "1.0.0"
    }

# ---------------------------------------------------
# Register Routers
# ---------------------------------------------------

app.include_router(environment_router)

# ---------------------------------------------------
# Health Check
# ---------------------------------------------------

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "service": "Driver Risk Intelligence Platform"
    }

# ---------------------------------------------------
# API Information
# ---------------------------------------------------

@app.get("/api-info")
def api_info():
    return {
        "available_modules": [
            "Environment Intelligence"
        ],
        "available_routes": [
            "/environment/health",
            "/environment/info",
            "/environment/all",
            "/environment/dashboard-summary",
            "/environment/high-risk-areas",
            "/environment/risk-distribution",
            "/environment/weather-analysis",
            "/environment/road-quality",
            "/environment/aqi",
            "/environment/waterlogging",
            "/environment/traffic",
            "/environment/time-analysis",
            "/environment/dangerous-roads",
            "/environment/area/{area_name}",
            "/environment/search",
            "/environment/filter",
            "/environment/live-risk",
            "/environment/export"
        ]
    }
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.database import engine, Base
from app.models import *  # Ensure all models are loaded
from app.api.v1 import (
    auth, analyze, incidents, dashboard, threats,
    policies, awareness, reports, audit, settings as settings_api,
    copilot, domain_intel, ip_reputation, ioc_analyzer, assets, attack_path
)

# Auto-create tables for SQLite / local DB startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Autonomous Phishing & Digital Fraud Defense Platform for SMEs — API Engine",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routers
app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(analyze.router, prefix=settings.API_V1_STR)
app.include_router(incidents.router, prefix=settings.API_V1_STR)
app.include_router(dashboard.router, prefix=settings.API_V1_STR)
app.include_router(threats.router, prefix=settings.API_V1_STR)
app.include_router(policies.router, prefix=settings.API_V1_STR)
app.include_router(awareness.router, prefix=settings.API_V1_STR)
app.include_router(reports.router, prefix=settings.API_V1_STR)
app.include_router(audit.router, prefix=settings.API_V1_STR)
app.include_router(settings_api.router, prefix=settings.API_V1_STR)

# Extended Autonomous Platform API Routers
app.include_router(copilot.router, prefix=settings.API_V1_STR)
app.include_router(domain_intel.router, prefix=settings.API_V1_STR)
app.include_router(ip_reputation.router, prefix=settings.API_V1_STR)
app.include_router(ioc_analyzer.router, prefix=settings.API_V1_STR)
app.include_router(assets.router, prefix=settings.API_V1_STR)
app.include_router(attack_path.router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "tagline": "Autonomous AI Cybersecurity & Digital Fraud Defense Platform for SMEs",
        "version": "2.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

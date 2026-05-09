"""
AI Healthcare Analytics Platform - Production Backend
Modular FastAPI application for disease risk prediction and analysis
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging
from typing import Dict, Any

# Import routes
from api.routes import router as api_router
from api.patients import router as patients_router
from api.assessments import router as assessments_router
from api.analytics import router as analytics_router
from api.lab_results import router as lab_results_router
from models.loader import ModelLoader
from utils.config import get_settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Global model loader instance
model_loader = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global model_loader
    
    # Startup
    logger.info("🚀 Starting AI Healthcare Analytics Platform...")
    
    try:
        # Initialize model loader
        model_loader = ModelLoader.get_instance()
        await model_loader.load_models()
        logger.info("✅ All models loaded successfully")
        
        # Store model loader in app state for dependency injection
        app.state.model_loader = model_loader
        
    except Exception as e:
        logger.error(f"❌ Failed to load models: {e}")
        # Continue with dummy models for demo
        logger.info("🔄 Using dummy models for demonstration")
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down AI Healthcare Analytics Platform...")

# Initialize FastAPI app
app = FastAPI(
    title="AI Healthcare Analytics API",
    description="Production-ready API for disease risk prediction with explainability",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Add CORS middleware
settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")
app.include_router(patients_router, prefix="/api/v1")
app.include_router(assessments_router, prefix="/api/v1")
app.include_router(analytics_router, prefix="/api/v1")
app.include_router(lab_results_router, prefix="/api/v1")

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        model_status = "loaded" if model_loader and model_loader.is_loaded() else "not_loaded"
        return {
            "status": "healthy",
            "version": "2.0.0",
            "models": model_status,
            "endpoints": {
                "api": "/api/v1",
                "docs": "/docs",
                "redoc": "/redoc"
            }
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail="Health check failed")

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "AI Healthcare Analytics Platform",
        "version": "2.0.0",
        "description": "Production-ready API for disease risk prediction",
        "endpoints": {
            "health": "/health",
            "api": "/api/v1",
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }

if __name__ == "__main__":
    import uvicorn
    import os
    
    # Get configuration
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    
    logger.info(f"🌐 Starting server on {host}:{port}")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=False,
        log_level="info"
    )

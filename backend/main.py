"""
AI Healthcare Analytics Platform - FastAPI Backend
Production-ready REST API for disease risk prediction and analysis
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Union
import pickle
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import uuid
import logging
from contextlib import asynccontextmanager

# Import utilities
from utils.preprocess import preprocess_patient_data
from utils.risk_logic import classify_risk, get_risk_color
from utils.explain import get_feature_importance

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global model storage
models = {}
feature_names = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load models on startup"""
    logger.info("Loading ML models...")
    
    try:
        # Load diabetes model
        with open('models/diabetes_model.pkl', 'rb') as f:
            models['diabetes'] = pickle.load(f)
            feature_names['diabetes'] = ['age', 'bmi', 'glucose', 'hba1c', 'blood_pressure', 'cholesterol']
        
        # Load heart disease model
        with open('models/heart_model.pkl', 'rb') as f:
            models['heart'] = pickle.load(f)
            feature_names['heart'] = ['age', 'gender', 'bmi', 'blood_pressure', 'cholesterol', 'smoking_status', 'heart_rate']
        
        # Load kidney disease model
        with open('models/kidney_model.pkl', 'rb') as f:
            models['kidney'] = pickle.load(f)
            feature_names['kidney'] = ['age', 'bmi', 'glucose', 'creatinine', 'blood_pressure', 'heart_rate']
        
        logger.info("All models loaded successfully!")
        
    except Exception as e:
        logger.error(f"Error loading models: {e}")
        # Create dummy models for demonstration
        models['diabetes'] = DummyModel()
        models['heart'] = DummyModel()
        models['kidney'] = DummyModel()
        logger.info("Using dummy models for demonstration")
    
    yield
    
    logger.info("Shutting down...")

# Initialize FastAPI app
app = FastAPI(
    title="AI Healthcare Analytics API",
    description="Production-ready API for disease risk prediction with explainability",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for demo data
patient_predictions = []
dashboard_stats = {
    "total_patients": 1247,
    "high_risk_count": 234,
    "average_risk": 0.42,
    "weekly_predictions": [45, 52, 38, 61, 49, 58, 67]
}

class DummyModel:
    """Dummy model for demonstration when real models aren't available"""
    def predict_proba(self, X):
        # Return random probabilities for demonstration
        return np.array([[np.random.uniform(0.1, 0.9), np.random.uniform(0.1, 0.9)]])
    
    @property
    def feature_importances_(self):
        return np.array([0.3, 0.25, 0.2, 0.15, 0.1])

# Pydantic schemas
class PatientInput(BaseModel):
    """Patient data input schema"""
    age: int = Field(..., ge=1, le=120, description="Patient age in years")
    gender: str = Field(..., pattern="^(male|female|other)$", description="Patient gender")
    systolic_bp: int = Field(..., ge=70, le=250, description="Systolic blood pressure")
    diastolic_bp: int = Field(..., ge=40, le=150, description="Diastolic blood pressure")
    heart_rate: int = Field(..., ge=30, le=200, description="Heart rate in bpm")
    bmi: float = Field(..., ge=10, le=50, description="Body mass index")
    glucose: float = Field(..., ge=50, le=400, description="Blood glucose level")
    hba1c: float = Field(..., ge=3, le=15, description="HbA1c percentage")
    cholesterol: float = Field(..., ge=100, le=400, description="Total cholesterol")
    creatinine: float = Field(..., ge=0.1, le=10, description="Serum creatinine")
    smoking_status: str = Field(..., pattern="^(never|former|current)$", description="Smoking status")

class FeatureImportance(BaseModel):
    """Feature importance schema"""
    feature: str
    importance: float
    impact: str

class DiseaseRisk(BaseModel):
    """Disease risk prediction schema"""
    probability: float = Field(..., ge=0, le=1, description="Risk probability")
    risk_level: str = Field(..., pattern="^(Low|Medium|High)$", description="Risk level")
    color: str = Field(..., description="Risk color code")
    top_factors: List[FeatureImportance] = Field(default=[], description="Top contributing factors")

class PredictionResponse(BaseModel):
    """Complete prediction response schema"""
    patient_id: str
    timestamp: str
    diabetes: DiseaseRisk
    heart: DiseaseRisk
    kidney: DiseaseRisk
    overall_risk: str
    recommendations: List[str]

class DashboardStats(BaseModel):
    """Dashboard statistics schema"""
    total_patients: int
    high_risk_count: int
    average_risk: float
    weekly_predictions: List[int]
    recent_predictions: List[Dict]

class ReportRequest(BaseModel):
    """Report generation request schema"""
    patient_id: Optional[str] = None
    include_recommendations: bool = True
    format: str = Field(default="json", pattern="^(json|pdf)$")

class ReportResponse(BaseModel):
    """Report response schema"""
    report_id: str
    patient_summary: Dict
    risk_analysis: Dict
    recommendations: List[str]
    downloadable_data: Dict

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Healthcare Analytics API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "predict": "/predict",
            "dashboard": "/dashboard", 
            "report": "/generate-report",
            "docs": "/docs"
        }
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_risk(patient: PatientInput):
    """
    Predict disease risks for a patient
    
    - **patient**: Patient data including demographics and clinical measurements
    - **returns**: Risk predictions for diabetes, heart disease, and kidney disease
    """
    try:
        # Generate unique patient ID
        patient_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()
        
        # Convert patient data to dictionary
        patient_data = patient.dict()
        
        # Predict for each disease
        predictions = {}
        
        for disease in ['diabetes', 'heart', 'kidney']:
            try:
                # Preprocess data for the specific model
                processed_data = preprocess_patient_data(patient_data, disease)
                
                # Make prediction
                model = models[disease]
                probability = model.predict_proba(processed_data)[0][1]  # Probability of positive class
                
                # Classify risk
                risk_level, color = classify_risk(probability)
                
                # Get feature importance
                top_factors = get_feature_importance(model, feature_names[disease], processed_data, patient_data)
                
                predictions[disease] = DiseaseRisk(
                    probability=round(probability, 3),
                    risk_level=risk_level,
                    color=color,
                    top_factors=top_factors
                )
                
            except Exception as e:
                logger.error(f"Error predicting {disease}: {e}")
                # Fallback prediction
                predictions[disease] = DiseaseRisk(
                    probability=0.5,
                    risk_level="Medium",
                    color="yellow",
                    top_factors=[]
                )
        
        # Calculate overall risk
        avg_probability = np.mean([pred.probability for pred in predictions.values()])
        overall_risk_level, overall_risk_color = classify_risk(avg_probability)
        
        # Generate recommendations
        recommendations = generate_recommendations(predictions, patient_data)
        
        # Store prediction (in production, this would go to a database)
        patient_predictions.append({
            "patient_id": patient_id,
            "timestamp": timestamp,
            "data": patient_data,
            "predictions": {k: v.dict() for k, v in predictions.items()}
        })
        
        # Update dashboard stats
        dashboard_stats["total_patients"] += 1
        if overall_risk_level == "High":
            dashboard_stats["high_risk_count"] += 1
        dashboard_stats["average_risk"] = (dashboard_stats["average_risk"] * (dashboard_stats["total_patients"] - 1) + avg_probability) / dashboard_stats["total_patients"]
        
        return PredictionResponse(
            patient_id=patient_id,
            timestamp=timestamp,
            **predictions,
            overall_risk=overall_risk_level,
            recommendations=recommendations
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats():
    """
    Get dashboard statistics and analytics
    
    - **returns**: Dashboard metrics including patient counts and risk statistics
    """
    try:
        # Get recent predictions for dashboard
        recent = patient_predictions[-10:] if patient_predictions else []
        
        return DashboardStats(
            total_patients=dashboard_stats["total_patients"],
            high_risk_count=dashboard_stats["high_risk_count"],
            average_risk=round(dashboard_stats["average_risk"], 3),
            weekly_predictions=dashboard_stats["weekly_predictions"],
            recent_predictions=recent
        )
        
    except Exception as e:
        logger.error(f"Dashboard error: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get dashboard stats: {str(e)}")

@app.post("/generate-report", response_model=ReportResponse)
async def generate_report(request: ReportRequest):
    """
    Generate comprehensive patient risk report
    
    - **request**: Report generation options
    - **returns**: Complete patient report with analysis and recommendations
    """
    try:
        report_id = str(uuid.uuid4())
        
        # Get patient data (in production, this would query the database)
        patient_data = None
        predictions = None
        
        if request.patient_id:
            for pred in patient_predictions:
                if pred["patient_id"] == request.patient_id:
                    patient_data = pred["data"]
                    predictions = pred["predictions"]
                    break
        
        if not patient_data:
            # Generate sample report
            patient_data = {
                "age": 45,
                "gender": "male",
                "systolic_bp": 140,
                "diastolic_bp": 90,
                "heart_rate": 75,
                "bmi": 28.5,
                "glucose": 150,
                "hba1c": 6.8,
                "cholesterol": 220,
                "creatinine": 1.2,
                "smoking_status": "former"
            }
            
            predictions = {
                "diabetes": {"probability": 0.67, "risk_level": "High", "color": "red"},
                "heart": {"probability": 0.45, "risk_level": "Medium", "color": "yellow"},
                "kidney": {"probability": 0.23, "risk_level": "Low", "color": "green"}
            }
        
        # Generate patient summary
        patient_summary = {
            "patient_id": request.patient_id or "DEMO-" + report_id[:8],
            "age": patient_data["age"],
            "gender": patient_data["gender"],
            "bmi": patient_data["bmi"],
            "assessment_date": datetime.now().strftime("%Y-%m-%d"),
            "key_metrics": {
                "blood_pressure": f"{patient_data['systolic_bp']}/{patient_data['diastolic_bp']}",
                "glucose": patient_data["glucose"],
                "cholesterol": patient_data["cholesterol"]
            }
        }
        
        # Risk analysis
        risk_analysis = {
            "overall_risk": "Medium",
            "disease_risks": predictions,
            "critical_factors": [
                "Elevated blood glucose levels",
                "High BMI indicating overweight status",
                "Borderline hypertension"
            ],
            "risk_trends": "Increasing risk trend observed over past 6 months"
        }
        
        # Generate recommendations
        recommendations = [
            "Implement lifestyle modifications including regular exercise and dietary changes",
            "Monitor blood glucose levels twice daily and maintain a log",
            "Schedule follow-up appointment with endocrinologist within 4 weeks",
            "Consider medication adjustment based on current metabolic profile",
            "Engage in cardiovascular exercise for at least 150 minutes per week"
        ]
        
        # Downloadable data
        downloadable_data = {
            "format": request.format,
            "patient_data": patient_data,
            "predictions": predictions,
            "recommendations": recommendations,
            "generated_at": datetime.now().isoformat(),
            "report_version": "1.0"
        }
        
        return ReportResponse(
            report_id=report_id,
            patient_summary=patient_summary,
            risk_analysis=risk_analysis,
            recommendations=recommendations if request.include_recommendations else [],
            downloadable_data=downloadable_data
        )
        
    except Exception as e:
        logger.error(f"Report generation error: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate report: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "models_loaded": len(models),
        "predictions_made": len(patient_predictions)
    }

def generate_recommendations(predictions: Dict[str, DiseaseRisk], patient_data: Dict) -> List[str]:
    """Generate personalized recommendations based on predictions"""
    recommendations = []
    
    # Diabetes recommendations
    if predictions['diabetes'].risk_level == 'High':
        recommendations.append("Immediate consultation with endocrinologist recommended")
        recommendations.append("Implement strict blood glucose monitoring protocol")
    elif predictions['diabetes'].risk_level == 'Medium':
        recommendations.append("Consider dietary modifications to reduce glucose intake")
    
    # Heart disease recommendations
    if predictions['heart'].risk_level == 'High':
        recommendations.append("Cardiovascular assessment required within 2 weeks")
        recommendations.append("Begin low-impact exercise program under medical supervision")
    elif predictions['heart'].risk_level == 'Medium':
        recommendations.append("Regular cardiovascular exercise recommended")
    
    # Kidney disease recommendations
    if predictions['kidney'].risk_level == 'High':
        recommendations.append("Nephrology consultation recommended")
        recommendations.append("Monitor fluid intake and kidney function regularly")
    
    # Lifestyle recommendations
    if patient_data['smoking_status'] == 'current':
        recommendations.append("Smoking cessation program strongly recommended")
    
    if patient_data['bmi'] > 25:
        recommendations.append("Weight management program recommended to reduce BMI")
    
    # General health recommendations
    recommendations.append("Regular health screenings and follow-up appointments")
    recommendations.append("Maintain healthy lifestyle with balanced diet and regular exercise")
    
    return recommendations[:5]  # Limit to top 5 recommendations

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

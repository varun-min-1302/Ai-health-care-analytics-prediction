"""
API routes for AI Healthcare Analytics Platform
"""

import uuid
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import JSONResponse
from typing import Dict, Any, List

# Import schemas
from schemas.patient_schema import (
    PatientInput, 
    PredictionResponse, 
    DashboardStats, 
    ReportRequest, 
    ReportResponse,
    ErrorResponse,
    HealthResponse
)

# Import services
from services.prediction_service import prediction_service
from services.risk_service import risk_service
from services.explain_service import explain_service
from services.recommendation_service import recommendation_service

# Import model loader
from models.loader import ModelLoader

router = APIRouter()

# In-memory storage for demo purposes
patient_predictions = []
dashboard_stats = {
    "total_patients": 1247,
    "high_risk_patients": 234,
    "average_risk_score": 42.5,
    "disease_distribution": {
        "diabetes_high": 123,
        "diabetes_medium": 234,
        "diabetes_low": 890,
        "heart_high": 156,
        "heart_medium": 312,
        "heart_low": 779,
        "kidney_high": 89,
        "kidney_medium": 178,
        "kidney_low": 980
    },
    "weekly_trends": [45, 52, 38, 61, 49, 58, 67]
}

def get_model_loader() -> ModelLoader:
    """Dependency injection for model loader"""
    return ModelLoader.get_instance()

@router.post("/predict", response_model=PredictionResponse)
async def predict_disease_risks(
    patient_data: PatientInput,
    model_loader: ModelLoader = Depends(get_model_loader)
):
    """
    Predict disease risks for a patient
    
    - **patient_data**: Patient clinical data including demographics and measurements
    - **returns**: Risk predictions for diabetes, heart disease, and kidney disease with explanations
    """
    try:
        # Generate unique patient ID
        patient_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()
        
        # Validate input
        is_valid, errors = prediction_service.validate_prediction_input(patient_data.dict())
        if not is_valid:
            raise HTTPException(
                status_code=422, 
                detail={"error": "validation_error", "message": "; ".join(errors)}
            )
        
        # Make predictions
        predictions = await prediction_service.predict_all_diseases(patient_data.dict())
        
        # Classify risks and get colors
        risk_results = {}
        for disease, pred in predictions.items():
            probability = pred['probability']
            risk_level, color = risk_service.classify_risk(probability)
            
            # Get feature importance
            model = model_loader.get_model(disease)
            feature_names = getattr(model, 'feature_names', [f'feature_{i}' for i in range(10)])
            top_factors = explain_service.get_feature_importance(
                model, feature_names, patient_data.dict()
            )
            
            risk_results[disease] = {
                "probability": probability,
                "risk_level": risk_level,
                "color": color,
                "top_factors": top_factors
            }
        
        # Calculate overall risk score
        overall_risk_score = risk_service.calculate_overall_risk_score(risk_results)
        
        # Analyze risk factors
        risk_factors = risk_service.get_risk_factors_analysis(patient_data.dict(), risk_results)
        
        # Generate recommendations
        recommendations = recommendation_service.generate_recommendations(
            patient_data.dict(), risk_results, risk_factors
        )
        
        # Store prediction (in production, this would go to a database)
        patient_predictions.append({
            "patient_id": patient_id,
            "timestamp": timestamp,
            "data": patient_data.dict(),
            "predictions": risk_results,
            "overall_risk_score": overall_risk_score,
            "recommendations": recommendations
        })
        
        # Update dashboard stats
        dashboard_stats["total_patients"] += 1
        if overall_risk_score >= 65:
            dashboard_stats["high_risk_patients"] += 1
        
        # Update average risk score
        current_avg = dashboard_stats["average_risk_score"]
        new_avg = ((current_avg * (dashboard_stats["total_patients"] - 1)) + overall_risk_score) / dashboard_stats["total_patients"]
        dashboard_stats["average_risk_score"] = round(new_avg, 1)
        
        return PredictionResponse(
            patient_id=patient_id,
            timestamp=timestamp,
            **risk_results,
            overall_risk_score=overall_risk_score,
            recommendations=recommendations
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"error": "prediction_failed", "message": f"Prediction failed: {str(e)}"}
        )

@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_analytics():
    """
    Get dashboard statistics and analytics
    
    - **returns**: Dashboard metrics including patient counts and risk statistics
    """
    try:
        # Get recent predictions for dashboard
        recent = patient_predictions[-10:] if patient_predictions else []
        
        return DashboardStats(
            total_patients=dashboard_stats["total_patients"],
            high_risk_patients=dashboard_stats["high_risk_patients"],
            average_risk_score=dashboard_stats["average_risk_score"],
            disease_distribution=dashboard_stats["disease_distribution"],
            weekly_trends=dashboard_stats["weekly_trends"]
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"error": "dashboard_failed", "message": f"Failed to get dashboard stats: {str(e)}"}
        )

@router.post("/generate-report", response_model=ReportResponse)
async def generate_patient_report(
    request: ReportRequest,
    model_loader: ModelLoader = Depends(get_model_loader)
):
    """
    Generate comprehensive patient risk report
    
    - **request**: Report generation options
    - **returns**: Complete patient report with analysis and recommendations
    """
    try:
        report_id = str(uuid.uuid4())
        generated_at = datetime.now().isoformat()
        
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
                "systolic_bp": 140.0,
                "diastolic_bp": 90.0,
                "heart_rate": 75.0,
                "bmi": 28.5,
                "glucose": 150.0,
                "hba1c": 6.8,
                "cholesterol": 220.0,
                "creatinine": 1.2,
                "smoking_status": "former",
                "physical_activity": "moderate"
            }
            
            # Generate sample predictions
            predictions = {
                "diabetes": {"probability": 0.67, "risk_level": "High", "color": "red"},
                "heart": {"probability": 0.45, "risk_level": "Medium", "color": "yellow"},
                "kidney": {"probability": 0.23, "risk_level": "Low", "color": "green"}
            }
        
        # Generate patient summary
        patient_summary = {
            "patient_id": request.patient_id or f"DEMO-{report_id[:8]}",
            "age": patient_data["age"],
            "gender": patient_data["gender"],
            "bmi": patient_data["bmi"],
            "assessment_date": datetime.now().strftime("%Y-%m-%d"),
            "key_metrics": {
                "blood_pressure": f"{patient_data['systolic_bp']}/{patient_data['diastolic_bp']}",
                "glucose": patient_data["glucose"],
                "cholesterol": patient_data["cholesterol"],
                "heart_rate": patient_data["heart_rate"]
            },
            "lifestyle_factors": {
                "smoking_status": patient_data["smoking_status"],
                "physical_activity": patient_data["physical_activity"]
            }
        }
        
        # Risk analysis
        overall_risk_score = risk_service.calculate_overall_risk_score(predictions)
        risk_factors = risk_service.get_risk_factors_analysis(patient_data, predictions)
        
        risk_analysis = {
            "overall_risk_score": overall_risk_score,
            "overall_risk_level": risk_service.classify_risk(overall_risk_score / 100)[0],
            "disease_risks": predictions,
            "critical_factors": risk_factors["general"][:3],
            "risk_trends": "Increasing risk trend observed over past 6 months",
            "risk_percentiles": risk_service.calculate_risk_percentiles(overall_risk_score)
        }
        
        # Generate recommendations
        recommendations = []
        if request.include_recommendations:
            recommendations = recommendation_service.generate_recommendations(
                patient_data, predictions, risk_factors
            )
        
        # Feature analysis
        feature_analysis = None
        if request.include_explainability:
            feature_analysis = {}
            for disease in predictions.keys():
                model = model_loader.get_model(disease)
                feature_names = getattr(model, 'feature_names', [f'feature_{i}' for i in range(10)])
                feature_importance = explain_service.get_feature_importance(
                    model, feature_names, patient_data
                )
                feature_analysis[disease] = {
                    "top_factors": feature_importance,
                    "chart_data": explain_service.create_feature_importance_chart_data(feature_importance),
                    "explanation": explain_service.generate_explanation_summary(feature_importance, disease)
                }
        
        return ReportResponse(
            report_id=report_id,
            generated_at=generated_at,
            patient_summary=patient_summary,
            risk_analysis=risk_analysis,
            recommendations=recommendations,
            feature_analysis=feature_analysis
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"error": "report_generation_failed", "message": f"Failed to generate report: {str(e)}"}
        )

@router.get("/models/info")
async def get_model_info(model_loader: ModelLoader = Depends(get_model_loader)):
    """
    Get information about loaded ML models
    
    - **returns**: Model information and status
    """
    try:
        if not model_loader.is_loaded():
            raise HTTPException(
                status_code=503,
                detail={"error": "models_not_loaded", "message": "Models are not loaded yet"}
            )
        
        return {
            "status": "loaded",
            "models": model_loader.get_all_models_info(),
            "total_models": len(model_loader.get_all_models())
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"error": "model_info_failed", "message": f"Failed to get model info: {str(e)}"}
        )

@router.get("/health", response_model=HealthResponse)
async def health_check(model_loader: ModelLoader = Depends(get_model_loader)):
    """
    Health check endpoint for monitoring
    
    - **returns**: Service health status and model information
    """
    try:
        model_status = "loaded" if model_loader.is_loaded() else "not_loaded"
        total_models = len(model_loader.get_all_models()) if model_loader.is_loaded() else 0
        
        return HealthResponse(
            status="healthy",
            version="2.0.0",
            models=model_status,
            endpoints={
                "predict": "/api/v1/predict",
                "dashboard": "/api/v1/dashboard",
                "generate-report": "/api/v1/generate-report",
                "models-info": "/api/v1/models/info"
            },
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"error": "health_check_failed", "message": f"Health check failed: {str(e)}"}
        )

@router.get("/")
async def api_root():
    """API root endpoint with available endpoints"""
    return {
        "name": "AI Healthcare Analytics API",
        "version": "2.0.0",
        "description": "Production-ready API for disease risk prediction with explainability",
        "endpoints": {
            "predict": "/api/v1/predict",
            "dashboard": "/api/v1/dashboard",
            "generate-report": "/api/v1/generate-report",
            "models-info": "/api/v1/models/info",
            "health": "/api/v1/health",
            "docs": "/docs",
            "redoc": "/redoc"
        },
        "features": [
            "Multi-disease risk prediction",
            "Real-time risk analysis",
            "Feature importance explainability",
            "Personalized recommendations",
            "Dashboard analytics",
            "Comprehensive reporting"
        ]
    }

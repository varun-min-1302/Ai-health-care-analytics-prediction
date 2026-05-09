"""
Assessment management API endpoints
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from database.connection import db
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/assessments", tags=["assessments"])

class AssessmentCreate(BaseModel):
    """Assessment creation schema"""
    patient_id: str = Field(..., min_length=1)  # Changed to string for UUID format
    systolic_bp: float = Field(..., ge=70, le=250)
    diastolic_bp: float = Field(..., ge=40, le=150)
    heart_rate: float = Field(..., ge=30, le=200)
    temperature: float = Field(..., ge=95, le=106)
    respiratory_rate: float = Field(..., ge=8, le=40)
    height: float = Field(..., ge=50, le=250)
    weight: float = Field(..., ge=20, le=500)
    bmi: float = Field(..., ge=10, le=50)
    glucose: float = Field(..., ge=50, le=400)
    hba1c: float = Field(..., ge=3, le=15)
    cholesterol: float = Field(..., ge=100, le=400)
    creatinine: float = Field(..., ge=0.1, le=10)
    diabetes_probability: float = Field(..., ge=0, le=1)
    diabetes_risk_level: str = Field(...)
    heart_probability: float = Field(..., ge=0, le=1)
    heart_risk_level: str = Field(...)
    kidney_probability: float = Field(..., ge=0, le=1)
    kidney_risk_level: str = Field(...)
    overall_risk_score: int = Field(..., ge=0, le=100)
    recommendations: Optional[List[str]] = Field(default=[])

class AssessmentResponse(BaseModel):
    """Assessment response schema"""
    assessment_id: str  # Changed to string for UUID format
    patient_id: str  # Changed to string for UUID format
    message: str = "Assessment saved successfully"

@router.post("", response_model=AssessmentResponse)
async def create_assessment(assessment: AssessmentCreate):
    """
    Save a new assessment with prediction results
    """
    try:
        assessment_data = {
            'patient_id': assessment.patient_id,
            'systolic_bp': assessment.systolic_bp,
            'diastolic_bp': assessment.diastolic_bp,
            'heart_rate': assessment.heart_rate,
            'temperature': assessment.temperature,
            'respiratory_rate': assessment.respiratory_rate,
            'height': assessment.height,
            'weight': assessment.weight,
            'bmi': assessment.bmi,
            'glucose': assessment.glucose,
            'hba1c': assessment.hba1c,
            'cholesterol': assessment.cholesterol,
            'creatinine': assessment.creatinine,
            'diabetes_probability': assessment.diabetes_probability,
            'diabetes_risk_level': assessment.diabetes_risk_level,
            'heart_probability': assessment.heart_probability,
            'heart_risk_level': assessment.heart_risk_level,
            'kidney_probability': assessment.kidney_probability,
            'kidney_risk_level': assessment.kidney_risk_level,
            'overall_risk_score': assessment.overall_risk_score,
            'recommendations': assessment.recommendations or []
        }
        
        assessment_id = db.create_assessment(assessment_data)
        
        return {
            "assessment_id": assessment_id,
            "patient_id": assessment.patient_id,
            "message": "Assessment saved successfully"
        }
    except Exception as e:
        logger.error(f"Error creating assessment: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to save assessment: {str(e)}")

@router.get("/{assessment_id}")
async def get_assessment(assessment_id: str):
    """Get assessment details by ID"""
    try:
        with db.get_cursor() as cursor:
            cursor.execute("""
                SELECT a.*, p.name as patient_name, p.age, p.gender
                FROM assessments a
                JOIN patients p ON a.patient_id = p.patient_id
                WHERE a.assessment_id = ?
            """, (assessment_id,))
            
            assessment = cursor.fetchone()
            
            if not assessment:
                raise HTTPException(status_code=404, detail="Assessment not found")
            
            return dict(assessment)
    except Exception as e:
        logger.error(f"Error getting assessment: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("")
async def get_all_assessments(limit: int = 50):
    """Get all assessments (paginated)"""
    try:
        with db.get_cursor() as cursor:
            cursor.execute("""
                SELECT a.*, p.name as patient_name, p.age, p.gender
                FROM assessments a
                JOIN patients p ON a.patient_id = p.patient_id
                ORDER BY a.created_at DESC
                LIMIT ?
            """, (limit,))
            
            assessments = cursor.fetchall()
            return {
                "count": len(assessments),
                "assessments": [dict(a) for a in assessments]
            }
    except Exception as e:
        logger.error(f"Error getting assessments: {e}")
        raise HTTPException(status_code=500, detail=str(e))

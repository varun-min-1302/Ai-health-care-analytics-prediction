"""
Patient management API endpoints
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Optional
from database.connection import db
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/patients", tags=["patients"])

class PatientCreate(BaseModel):
    """Patient creation schema"""
    name: str = Field(..., min_length=1, max_length=255)
    age: int = Field(..., ge=1, le=150)
    gender: str = Field(..., pattern="^(male|female|other)$")
    smoking_status: str = Field(default="never", pattern="^(never|former|current)$")
    alcohol_consumption: str = Field(default="none", pattern="^(none|moderate|heavy)$")
    physical_activity: str = Field(default="moderate", pattern="^(low|moderate|high)$")
    medical_conditions: Optional[List[str]] = Field(default=[])
    family_history: Optional[List[str]] = Field(default=[])

class PatientResponse(BaseModel):
    """Patient response schema"""
    patient_id: str  # Changed to string for UUID format
    name: str
    age: int
    gender: str
    message: str = "Patient created successfully"

@router.post("", response_model=PatientResponse)
async def create_patient(patient: PatientCreate):
    """
    Create a new patient
    Returns auto-generated patient_id
    """
    try:
        patient_data = {
            'name': patient.name,
            'age': patient.age,
            'gender': patient.gender,
            'smoking_status': patient.smoking_status,
            'alcohol_consumption': patient.alcohol_consumption,
            'physical_activity': patient.physical_activity,
            'medical_conditions': patient.medical_conditions or [],
            'family_history': patient.family_history or []
        }
        
        patient_id = db.create_patient(patient_data)
        
        return {
            "patient_id": patient_id,
            "name": patient.name,
            "age": patient.age,
            "gender": patient.gender,
            "message": "Patient created successfully"
        }
    except Exception as e:
        logger.error(f"Error creating patient: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create patient: {str(e)}")

@router.get("/{patient_id}")
async def get_patient(patient_id: str):
    """Get patient details by ID"""
    try:
        with db.get_cursor() as cursor:
            cursor.execute("SELECT * FROM patients WHERE patient_id = ?", (patient_id,))
            patient = cursor.fetchone()
            
            if not patient:
                raise HTTPException(status_code=404, detail="Patient not found")
            
            return dict(patient)
    except Exception as e:
        logger.error(f"Error getting patient: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{patient_id}/assessments")
async def get_patient_assessments(patient_id: str):
    """Get all assessments for a patient"""
    try:
        with db.get_cursor() as cursor:
            cursor.execute("""
                SELECT * FROM assessments
                WHERE patient_id = ?
                ORDER BY created_at DESC
            """, (patient_id,))
            assessments = [dict(row) for row in cursor.fetchall()]
        
        return {
            "patient_id": patient_id,
            "assessments": assessments
        }
    except Exception as e:
        logger.error(f"Error getting patient assessments: {e}")
        raise HTTPException(status_code=500, detail=str(e))

"""
Lab Results API endpoints
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from database.connection import db
import logging
import uuid

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/lab-results", tags=["lab-results"])

class LabResultCreate(BaseModel):
    """Lab result creation schema"""
    patient_id: str = Field(..., min_length=1)
    glucose: float = Field(..., ge=50, le=400)
    hba1c: float = Field(..., ge=3, le=15)
    cholesterol: float = Field(..., ge=100, le=400)
    hdl: Optional[float] = Field(None, ge=0, le=150)
    ldl: Optional[float] = Field(None, ge=0, le=500)
    triglycerides: Optional[float] = Field(None, ge=0, le=1000)
    creatinine: float = Field(..., ge=0.1, le=10)
    notes: Optional[str] = None

class LabResultResponse(BaseModel):
    """Lab result response schema"""
    lab_result_id: str
    patient_id: str
    message: str = "Lab results saved successfully"

@router.post("", response_model=LabResultResponse)
async def create_lab_result(lab_result: LabResultCreate):
    """
    Save lab results for a patient
    """
    try:
        # Generate UUID-based lab result ID
        lab_result_id = f"LAB-{str(uuid.uuid4())[:8].upper()}"
        
        with db.get_cursor(commit=True) as cursor:
            # Check if patient exists
            cursor.execute("SELECT patient_id FROM patients WHERE patient_id = ?", (lab_result.patient_id,))
            if not cursor.fetchone():
                raise HTTPException(status_code=404, detail="Patient not found")
            
            # Create lab_results table if it doesn't exist
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS lab_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    lab_result_id TEXT UNIQUE NOT NULL,
                    patient_id TEXT NOT NULL,
                    glucose REAL NOT NULL,
                    hba1c REAL NOT NULL,
                    cholesterol REAL NOT NULL,
                    hdl REAL,
                    ldl REAL,
                    triglycerides REAL,
                    creatinine REAL NOT NULL,
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Insert lab result
            cursor.execute("""
                INSERT INTO lab_results (lab_result_id, patient_id, glucose, hba1c, cholesterol, 
                                        hdl, ldl, triglycerides, creatinine, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                lab_result_id,
                lab_result.patient_id,
                lab_result.glucose,
                lab_result.hba1c,
                lab_result.cholesterol,
                lab_result.hdl,
                lab_result.ldl,
                lab_result.triglycerides,
                lab_result.creatinine,
                lab_result.notes
            ))
        
        logger.info(f"✅ Lab result created with ID: {lab_result_id}")
        
        return {
            "lab_result_id": lab_result_id,
            "patient_id": lab_result.patient_id,
            "message": "Lab results saved successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating lab result: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to save lab results: {str(e)}")

@router.get("/{patient_id}")
async def get_patient_lab_results(patient_id: str):
    """Get all lab results for a patient"""
    try:
        with db.get_cursor() as cursor:
            cursor.execute("""
                SELECT * FROM lab_results
                WHERE patient_id = ?
                ORDER BY created_at DESC
            """, (patient_id,))
            
            lab_results = [dict(row) for row in cursor.fetchall()]
            
            return {
                "patient_id": patient_id,
                "count": len(lab_results),
                "lab_results": lab_results
            }
    except Exception as e:
        logger.error(f"Error getting lab results: {e}")
        raise HTTPException(status_code=500, detail=str(e))

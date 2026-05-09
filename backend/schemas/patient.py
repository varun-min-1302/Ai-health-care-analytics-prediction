"""
Patient data schemas and validation models
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum

class GenderEnum(str, Enum):
    """Gender enumeration"""
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"

class SmokingStatusEnum(str, Enum):
    """Smoking status enumeration"""
    NEVER = "never"
    FORMER = "former"
    CURRENT = "current"

class RiskLevelEnum(str, Enum):
    """Risk level enumeration"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class PatientInput(BaseModel):
    """Comprehensive patient data input schema"""
    
    # Basic demographics
    age: int = Field(
        ..., 
        ge=1, 
        le=120, 
        description="Patient age in years",
        example=45
    )
    gender: GenderEnum = Field(
        ..., 
        description="Patient gender",
        example=GenderEnum.MALE
    )
    
    # Vital signs
    systolic_bp: int = Field(
        ..., 
        ge=70, 
        le=250, 
        description="Systolic blood pressure in mmHg",
        example=120
    )
    diastolic_bp: int = Field(
        ..., 
        ge=40, 
        le=150, 
        description="Diastolic blood pressure in mmHg",
        example=80
    )
    heart_rate: int = Field(
        ..., 
        ge=30, 
        le=200, 
        description="Heart rate in beats per minute",
        example=72
    )
    
    # Body measurements
    bmi: float = Field(
        ..., 
        ge=10, 
        le=50, 
        description="Body mass index",
        example=24.5
    )
    
    # Laboratory values
    glucose: float = Field(
        ..., 
        ge=50, 
        le=400, 
        description="Blood glucose level in mg/dL",
        example=95
    )
    hba1c: float = Field(
        ..., 
        ge=3, 
        le=15, 
        description="HbA1c percentage",
        example=5.4
    )
    cholesterol: float = Field(
        ..., 
        ge=100, 
        le=400, 
        description="Total cholesterol in mg/dL",
        example=185
    )
    creatinine: float = Field(
        ..., 
        ge=0.1, 
        le=10, 
        description="Serum creatinine in mg/dL",
        example=1.0
    )
    
    # Lifestyle factors
    smoking_status: SmokingStatusEnum = Field(
        ..., 
        description="Current smoking status",
        example=SmokingStatusEnum.NEVER
    )
    
    @validator('systolic_bp')
    def validate_systolic_bp(cls, v, values):
        """Validate systolic blood pressure against diastolic"""
        if 'diastolic_bp' in values and v <= values['diastolic_bp']:
            raise ValueError('Systolic blood pressure must be greater than diastolic')
        return v
    
    @validator('bmi')
    def validate_bmi(cls, v):
        """Validate BMI is within reasonable range"""
        if v < 10 or v > 50:
            raise ValueError('BMI must be between 10 and 50')
        return v
    
    @validator('glucose')
    def validate_glucose(cls, v):
        """Validate glucose levels"""
        if v < 50 or v > 400:
            raise ValueError('Glucose must be between 50 and 400 mg/dL')
        return v
    
    class Config:
        """Pydantic configuration"""
        schema_extra = {
            "example": {
                "age": 45,
                "gender": "male",
                "systolic_bp": 120,
                "diastolic_bp": 80,
                "heart_rate": 72,
                "bmi": 24.5,
                "glucose": 95,
                "hba1c": 5.4,
                "cholesterol": 185,
                "creatinine": 1.0,
                "smoking_status": "never"
            }
        }

class FeatureImportance(BaseModel):
    """Feature importance schema for explainability"""
    
    feature: str = Field(
        ..., 
        description="Feature name",
        example="glucose"
    )
    importance: float = Field(
        ..., 
        ge=0, 
        le=1, 
        description="Importance score (0-1)",
        example=0.24
    )
    impact: str = Field(
        ..., 
        description="Impact direction",
        example="increase"
    )

class DiseaseRisk(BaseModel):
    """Disease risk prediction schema"""
    
    probability: float = Field(
        ..., 
        ge=0, 
        le=1, 
        description="Risk probability (0-1)",
        example=0.67
    )
    risk_level: RiskLevelEnum = Field(
        ..., 
        description="Risk level classification",
        example=RiskLevelEnum.HIGH
    )
    color: str = Field(
        ..., 
        description="Risk color code for UI",
        example="red"
    )
    top_factors: List[FeatureImportance] = Field(
        default=[], 
        description="Top contributing factors",
        example=[
            {
                "feature": "glucose",
                "importance": 0.24,
                "impact": "increase"
            }
        ]
    )

class PredictionResponse(BaseModel):
    """Complete prediction response schema"""
    
    patient_id: str = Field(
        ..., 
        description="Unique patient identifier",
        example="550e8400-e29b-41d4-a716-446655440000"
    )
    timestamp: str = Field(
        ..., 
        description="Prediction timestamp",
        example="2024-01-15T10:30:00Z"
    )
    diabetes: DiseaseRisk = Field(..., description="Diabetes risk prediction")
    heart: DiseaseRisk = Field(..., description="Heart disease risk prediction")
    kidney: DiseaseRisk = Field(..., description="Kidney disease risk prediction")
    overall_risk: str = Field(
        ..., 
        description="Overall risk level",
        example="Medium"
    )
    recommendations: List[str] = Field(
        default=[], 
        description="Personalized recommendations",
        example=[
            "Implement lifestyle modifications including regular exercise",
            "Monitor blood glucose levels twice daily"
        ]
    )

class DashboardStats(BaseModel):
    """Dashboard statistics schema"""
    
    total_patients: int = Field(
        ..., 
        description="Total number of patients processed",
        example=1247
    )
    high_risk_count: int = Field(
        ..., 
        description="Number of high-risk patients",
        example=234
    )
    average_risk: float = Field(
        ..., 
        ge=0, 
        le=1, 
        description="Average risk score across all patients",
        example=0.42
    )
    weekly_predictions: List[int] = Field(
        ..., 
        description="Weekly prediction counts for last 7 days",
        example=[45, 52, 38, 61, 49, 58, 67]
    )
    recent_predictions: List[dict] = Field(
        default=[], 
        description="Recent prediction data",
        example=[]
    )

class ReportRequest(BaseModel):
    """Report generation request schema"""
    
    patient_id: Optional[str] = Field(
        None, 
        description="Patient ID for specific report",
        example="550e8400-e29b-41d4-a716-446655440000"
    )
    include_recommendations: bool = Field(
        default=True, 
        description="Include personalized recommendations"
    )
    format: str = Field(
        default="json", 
        pattern="^(json|pdf)$", 
        description="Report format"
    )

class ReportResponse(BaseModel):
    """Report response schema"""
    
    report_id: str = Field(
        ..., 
        description="Unique report identifier",
        example="report_550e8400-e29b-41d4-a716"
    )
    patient_summary: dict = Field(
        ..., 
        description="Patient summary information"
    )
    risk_analysis: dict = Field(
        ..., 
        description="Comprehensive risk analysis"
    )
    recommendations: List[str] = Field(
        default=[], 
        description="Personalized recommendations"
    )
    downloadable_data: dict = Field(
        ..., 
        description="Data ready for download"
    )

class HealthResponse(BaseModel):
    """Health check response schema"""
    
    status: str = Field(
        ..., 
        description="Service health status",
        example="healthy"
    )
    timestamp: str = Field(
        ..., 
        description="Health check timestamp",
        example="2024-01-15T10:30:00Z"
    )
    models_loaded: int = Field(
        ..., 
        description="Number of ML models loaded",
        example=3
    )
    predictions_made: int = Field(
        ..., 
        description="Total predictions made",
        example=1247
    )

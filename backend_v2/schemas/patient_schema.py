"""
Patient data schemas with comprehensive validation
"""

from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any, Union
from enum import Enum
from datetime import datetime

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

class PhysicalActivityEnum(str, Enum):
    """Physical activity level enumeration"""
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"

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
    systolic_bp: float = Field(
        ..., 
        ge=70, 
        le=250, 
        description="Systolic blood pressure in mmHg",
        example=120.0
    )
    diastolic_bp: float = Field(
        ..., 
        ge=40, 
        le=150, 
        description="Diastolic blood pressure in mmHg",
        example=80.0
    )
    heart_rate: float = Field(
        ..., 
        ge=30, 
        le=200, 
        description="Heart rate in beats per minute",
        example=72.0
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
        example=95.0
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
        example=185.0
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
    physical_activity: PhysicalActivityEnum = Field(
        ..., 
        description="Physical activity level",
        example=PhysicalActivityEnum.MODERATE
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
    
    def dict(self, **kwargs):
        """Override dict method to convert enums to strings"""
        data = super().dict(**kwargs)
        # Convert enum values to strings
        if 'gender' in data and hasattr(data['gender'], 'value'):
            data['gender'] = data['gender'].value
        if 'smoking_status' in data and hasattr(data['smoking_status'], 'value'):
            data['smoking_status'] = data['smoking_status'].value
        if 'physical_activity' in data and hasattr(data['physical_activity'], 'value'):
            data['physical_activity'] = data['physical_activity'].value
        return data
    
    @validator('hba1c')
    def validate_hba1c(cls, v):
        """Validate HbA1c levels"""
        if v < 3 or v > 15:
            raise ValueError('HbA1c must be between 3 and 15%')
        return v
    
    @validator('creatinine')
    def validate_creatinine(cls, v):
        """Validate creatinine levels"""
        if v < 0.1 or v > 10:
            raise ValueError('Creatinine must be between 0.1 and 10 mg/dL')
        return v
    
    class Config:
        """Pydantic configuration"""
        schema_extra = {
            "example": {
                "age": 45,
                "gender": "male",
                "systolic_bp": 120.0,
                "diastolic_bp": 80.0,
                "heart_rate": 72.0,
                "bmi": 24.5,
                "glucose": 95.0,
                "hba1c": 5.4,
                "cholesterol": 185.0,
                "creatinine": 1.0,
                "smoking_status": "never",
                "physical_activity": "moderate"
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
    value: Union[float, str, None] = Field(
        default=None,
        description="Patient's value for this feature",
        example=150.0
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
                "impact": "increase",
                "value": 150.0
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
    overall_risk_score: int = Field(
        ..., 
        ge=0, 
        le=100, 
        description="Overall risk score (0-100)",
        example=68
    )
    recommendations: List[str] = Field(
        default=[], 
        description="Personalized recommendations",
        example=[
            "Monitor blood pressure daily",
            "Reduce sodium intake"
        ]
    )

class DashboardStats(BaseModel):
    """Dashboard statistics schema"""
    
    total_patients: int = Field(
        ..., 
        description="Total number of patients processed",
        example=1247
    )
    high_risk_patients: int = Field(
        ..., 
        description="Number of high-risk patients",
        example=234
    )
    average_risk_score: float = Field(
        ..., 
        ge=0, 
        le=100, 
        description="Average risk score across all patients",
        example=42.5
    )
    disease_distribution: Dict[str, int] = Field(
        default={},
        description="Distribution of disease risks",
        example={
            "diabetes_high": 123,
            "heart_medium": 234,
            "kidney_low": 456
        }
    )
    weekly_trends: List[int] = Field(
        default=[],
        description="Weekly prediction counts for last 7 days",
        example=[45, 52, 38, 61, 49, 58, 67]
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
    include_explainability: bool = Field(
        default=True, 
        description="Include feature importance analysis"
    )

class ReportResponse(BaseModel):
    """Report response schema"""
    
    report_id: str = Field(
        ..., 
        description="Unique report identifier",
        example="report_550e8400-e29b-41d4-a716"
    )
    generated_at: str = Field(
        ..., 
        description="Report generation timestamp",
        example="2024-01-15T10:30:00Z"
    )
    patient_summary: Dict[str, Any] = Field(
        ..., 
        description="Patient summary information"
    )
    risk_analysis: Dict[str, Any] = Field(
        ..., 
        description="Comprehensive risk analysis"
    )
    recommendations: List[str] = Field(
        default=[], 
        description="Personalized recommendations"
    )
    feature_analysis: Optional[Dict[str, Any]] = Field(
        None,
        description="Feature importance analysis"
    )

class ErrorResponse(BaseModel):
    """Error response schema"""
    
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Error message")
    details: Optional[Dict[str, Any]] = Field(None, description="Additional error details")

class HealthResponse(BaseModel):
    """Health check response schema"""
    
    status: str = Field(..., description="Service health status")
    version: str = Field(..., description="API version")
    models: str = Field(..., description="Model loading status")
    endpoints: Dict[str, str] = Field(..., description="Available endpoints")
    timestamp: str = Field(..., description="Health check timestamp")

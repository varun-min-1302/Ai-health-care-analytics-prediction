"""
Data preprocessing utilities for ML models
"""

import numpy as np
import pandas as pd
from typing import Dict, Any, List, Tuple
import logging

logger = logging.getLogger(__name__)

class PatientDataPreprocessor:
    """Preprocessor for patient clinical data"""
    
    def __init__(self):
        self.feature_mappings = {
            'diabetes': [
                'age', 'bmi', 'glucose', 'hba1c', 'systolic_bp', 
                'diastolic_bp', 'cholesterol', 'smoking_status', 'physical_activity'
            ],
            'heart': [
                'age', 'gender', 'bmi', 'systolic_bp', 'diastolic_bp',
                'cholesterol', 'heart_rate', 'smoking_status', 'physical_activity'
            ],
            'kidney': [
                'age', 'bmi', 'glucose', 'creatinine', 'systolic_bp',
                'diastolic_bp', 'heart_rate', 'physical_activity'
            ]
        }
    
    def preprocess(self, patient_data: Dict[str, Any], disease: str) -> np.ndarray:
        """
        Preprocess patient data for specific disease model
        
        Args:
            patient_data: Raw patient data dictionary
            disease: Target disease ('diabetes', 'heart', 'kidney')
        
        Returns:
            Processed numpy array ready for model prediction
        """
        try:
            # Extract and normalize features based on disease
            if disease == 'diabetes':
                features = self._extract_diabetes_features(patient_data)
            elif disease == 'heart':
                features = self._extract_heart_features(patient_data)
            elif disease == 'kidney':
                features = self._extract_kidney_features(patient_data)
            else:
                raise ValueError(f"Unknown disease: {disease}")
            
            # Convert to numpy array and reshape for model
            processed_data = np.array(features, dtype=float).reshape(1, -1)
            
            # Apply scaling
            processed_data = self._apply_scaling(processed_data, disease)
            
            logger.debug(f"Successfully preprocessed data for {disease} model")
            return processed_data
            
        except Exception as e:
            logger.error(f"Error preprocessing data for {disease}: {e}")
            raise
    
    def _extract_diabetes_features(self, data: Dict[str, Any]) -> List[float]:
        """Extract features for diabetes prediction model"""
        
        features = [
            data['age'],
            data['bmi'],
            data['glucose'],
            data['hba1c'],
            data['systolic_bp'],
            data['diastolic_bp'],
            data['cholesterol'],
            # Encode smoking status
            self._encode_smoking_status(data['smoking_status']),
            # Encode physical activity
            self._encode_physical_activity(data['physical_activity'])
        ]
        
        # Add derived features
        features.extend([
            # Glucose to HbA1c ratio
            data['glucose'] / max(data['hba1c'], 0.1),
            # Average blood pressure
            (data['systolic_bp'] + data['diastolic_bp']) / 2,
            # BMI category indicator
            1.0 if data['bmi'] > 25 else 0.0,
            # Age category
            1.0 if data['age'] > 45 else 0.0
        ])
        
        return features
    
    def _extract_heart_features(self, data: Dict[str, Any]) -> List[float]:
        """Extract features for heart disease prediction model"""
        
        features = [
            data['age'],
            # Encode gender
            self._encode_gender(data['gender']),
            data['bmi'],
            data['systolic_bp'],
            data['diastolic_bp'],
            data['cholesterol'],
            data['heart_rate'],
            # Encode smoking status
            self._encode_smoking_status(data['smoking_status']),
            # Encode physical activity
            self._encode_physical_activity(data['physical_activity'])
        ]
        
        # Add derived features
        features.extend([
            # Pulse pressure
            data['systolic_bp'] - data['diastolic_bp'],
            # Mean arterial pressure
            (data['systolic_bp'] + 2 * data['diastolic_bp']) / 3,
            # Age*BMI interaction
            data['age'] * data['bmi'] / 100,
            # Hypertension indicator
            1.0 if data['systolic_bp'] > 140 or data['diastolic_bp'] > 90 else 0.0,
            # Cholesterol ratio (total cholesterol to age)
            data['cholesterol'] / max(data['age'], 1)
        ])
        
        return features
    
    def _extract_kidney_features(self, data: Dict[str, Any]) -> List[float]:
        """Extract features for kidney disease prediction model"""
        
        features = [
            data['age'],
            data['bmi'],
            data['glucose'],
            data['creatinine'],
            data['systolic_bp'],
            data['diastolic_bp'],
            data['heart_rate'],
            # Encode physical activity
            self._encode_physical_activity(data['physical_activity'])
        ]
        
        # Add derived features
        features.extend([
            # Estimated GFR (simplified calculation)
            max(140 - data['age'], 40) * 70 / (72 * max(data['creatinine'], 0.1)),
            # Glucose to creatinine ratio
            data['glucose'] / max(data['creatinine'], 0.1),
            # Blood pressure category
            2.0 if data['systolic_bp'] > 160 else 
            1.0 if data['systolic_bp'] > 140 else 0.0,
            # Age category for kidney risk
            2.0 if data['age'] > 65 else 
            1.0 if data['age'] > 45 else 0.0,
            # BMI impact on kidney
            1.0 if data['bmi'] > 30 else 0.5 if data['bmi'] > 25 else 0.0
        ])
        
        return features
    
    def _encode_gender(self, gender: str) -> float:
        """Encode gender as numeric value"""
        encoding = {'male': 1.0, 'female': 0.0, 'other': 0.5}
        return encoding.get(gender.lower(), 0.5)
    
    def _encode_smoking_status(self, status) -> float:
        """Encode smoking status as numeric value"""
        # Handle enum values by converting to string
        if hasattr(status, 'value'):
            status_str = status.value
        elif isinstance(status, str):
            status_str = status
        else:
            status_str = str(status)
        
        encoding = {'current': 1.0, 'former': 0.5, 'never': 0.0}
        return encoding.get(status_str, 0.0)
    
    def _encode_physical_activity(self, activity) -> float:
        """Encode physical activity as numeric value"""
        # Handle enum values by converting to string
        if hasattr(activity, 'value'):
            activity_str = activity.value
        elif isinstance(activity, str):
            activity_str = activity
        else:
            activity_str = str(activity)
        
        encoding = {'high': 1.0, 'moderate': 0.5, 'low': 0.0}
        return encoding.get(activity_str, 0.0)
    
    def _apply_scaling(self, data: np.ndarray, disease: str) -> np.ndarray:
        """
        Apply feature scaling based on disease model requirements
        
        Args:
            data: Raw feature array
            disease: Target disease model
        
        Returns:
            Scaled feature array
        """
        try:
            # Define scaling parameters for each disease model
            scaling_params = {
                'diabetes': {
                    'age': (18, 80),
                    'bmi': (15, 40),
                    'glucose': (70, 200),
                    'hba1c': (4, 10),
                    'systolic_bp': (90, 180),
                    'diastolic_bp': (60, 120),
                    'cholesterol': (150, 300)
                },
                'heart': {
                    'age': (25, 85),
                    'bmi': (18, 35),
                    'systolic_bp': (90, 200),
                    'diastolic_bp': (60, 120),
                    'cholesterol': (150, 350),
                    'heart_rate': (50, 120)
                },
                'kidney': {
                    'age': (20, 80),
                    'bmi': (16, 35),
                    'glucose': (80, 250),
                    'creatinine': (0.5, 3.0),
                    'systolic_bp': (90, 180),
                    'diastolic_bp': (60, 110),
                    'heart_rate': (60, 100)
                }
            }
            
            params = scaling_params.get(disease, {})
            
            # Apply min-max scaling
            scaled_data = data.copy().flatten()
            
            if disease == 'diabetes':
                # Scale diabetes features
                feature_names = [
                    'age', 'bmi', 'glucose', 'hba1c', 'systolic_bp', 'diastolic_bp', 
                    'cholesterol', 'smoking_status', 'physical_activity', 
                    'glucose_hba1c_ratio', 'avg_bp', 'bmi_indicator', 'age_indicator'
                ]
                
                for i, feature in enumerate(feature_names):
                    if i < len(scaled_data) and feature in params:
                        min_val, max_val = params[feature]
                        scaled_data[i] = (scaled_data[i] - min_val) / (max_val - min_val)
                        scaled_data[i] = np.clip(scaled_data[i], 0, 1)
                        
            elif disease == 'heart':
                # Scale heart disease features
                feature_names = [
                    'age', 'gender', 'bmi', 'systolic_bp', 'diastolic_bp', 'cholesterol', 
                    'heart_rate', 'smoking_status', 'physical_activity', 'pulse_pressure', 
                    'mean_arterial_pressure', 'age_bmi_interaction', 'hypertension_indicator', 
                    'cholesterol_age_ratio'
                ]
                
                for i, feature in enumerate(feature_names):
                    if i < len(scaled_data) and feature in params:
                        min_val, max_val = params[feature]
                        scaled_data[i] = (scaled_data[i] - min_val) / (max_val - min_val)
                        scaled_data[i] = np.clip(scaled_data[i], 0, 1)
                        
            elif disease == 'kidney':
                # Scale kidney disease features
                feature_names = [
                    'age', 'bmi', 'glucose', 'creatinine', 'systolic_bp', 'diastolic_bp', 
                    'heart_rate', 'physical_activity', 'estimated_gfr', 'glucose_creatinine_ratio', 
                    'bp_category', 'age_category', 'bmi_impact'
                ]
                
                for i, feature in enumerate(feature_names):
                    if i < len(scaled_data) and feature in params:
                        min_val, max_val = params[feature]
                        scaled_data[i] = (scaled_data[i] - min_val) / (max_val - min_val)
                        scaled_data[i] = np.clip(scaled_data[i], 0, 1)
            
            return scaled_data.reshape(1, -1)
            
        except Exception as e:
            logger.error(f"Error applying scaling: {e}")
            # Return original data if scaling fails
            return data
    
    def validate_input_data(self, patient_data: Dict[str, Any]) -> bool:
        """
        Validate patient input data
        
        Args:
            patient_data: Patient data dictionary
        
        Returns:
            True if valid, False otherwise
        """
        required_fields = [
            'age', 'gender', 'systolic_bp', 'diastolic_bp', 'heart_rate',
            'bmi', 'glucose', 'hba1c', 'cholesterol', 'creatinine', 
            'smoking_status', 'physical_activity'
        ]
        
        # Check all required fields are present
        for field in required_fields:
            if field not in patient_data:
                logger.error(f"Missing required field: {field}")
                return False
        
        # Validate value ranges
        validations = {
            'age': (1, 120),
            'systolic_bp': (70, 250),
            'diastolic_bp': (40, 150),
            'heart_rate': (30, 200),
            'bmi': (10, 50),
            'glucose': (50, 400),
            'hba1c': (3, 15),
            'cholesterol': (100, 400),
            'creatinine': (0.1, 10)
        }
        
        for field, (min_val, max_val) in validations.items():
            value = patient_data.get(field)
            if not isinstance(value, (int, float)) or not (min_val <= value <= max_val):
                logger.error(f"Invalid {field}: {value} (expected {min_val}-{max_val})")
                return False
        
        # Validate smoking status
        smoking_status = patient_data['smoking_status']
        if hasattr(smoking_status, 'value'):
            smoking_status_str = smoking_status.value
        else:
            smoking_status_str = str(smoking_status)
        
        if smoking_status_str not in ['current', 'former', 'never']:
            logger.error(f"Invalid smoking status: {smoking_status}")
            return False
        
        # Validate physical activity
        physical_activity = patient_data['physical_activity']
        if hasattr(physical_activity, 'value'):
            physical_activity_str = physical_activity.value
        else:
            physical_activity_str = str(physical_activity)
        
        if physical_activity_str not in ['low', 'moderate', 'high']:
            logger.error(f"Invalid physical activity: {physical_activity}")
            return False
        
        # Validate blood pressure relationship
        if patient_data['systolic_bp'] <= patient_data['diastolic_bp']:
            logger.error("Systolic BP must be greater than diastolic BP")
            return False
        
        return True
    
    def validate_input_data(self, patient_data: Dict[str, Any]) -> bool:
        """
        Validate patient input data
        
        Args:
            patient_data: Patient data dictionary
        
        Returns:
            True if valid, False otherwise
        """
        required_fields = [
            'age', 'gender', 'systolic_bp', 'diastolic_bp', 'heart_rate',
            'bmi', 'glucose', 'hba1c', 'cholesterol', 'creatinine', 
            'smoking_status', 'physical_activity'
        ]
            
        # Check all required fields are present
        for field in required_fields:
            if field not in patient_data:
                logger.error(f"Missing required field: {field}")
                return False
            
        # Validate value ranges
        validations = {
            'age': (1, 120),
            'systolic_bp': (70, 250),
            'diastolic_bp': (40, 150),
            'heart_rate': (30, 200),
            'bmi': (10, 50),
            'glucose': (50, 400),
            'hba1c': (3, 15),
            'cholesterol': (100, 400),
            'creatinine': (0.1, 10)
        }
            
        for field, (min_val, max_val) in validations.items():
            value = patient_data.get(field)
            if not isinstance(value, (int, float)) or not (min_val <= value <= max_val):
                logger.error(f"Invalid {field}: {value} (expected {min_val}-{max_val})")
                return False
            
        # Validate smoking status
        smoking_status = patient_data['smoking_status']
        if hasattr(smoking_status, 'value'):
            smoking_status_str = smoking_status.value
        else:
            smoking_status_str = str(smoking_status)
        
        if smoking_status_str not in ['current', 'former', 'never']:
            logger.error(f"Invalid smoking status: {smoking_status}")
            return False
        
        # Validate physical activity
        physical_activity = patient_data['physical_activity']
        if hasattr(physical_activity, 'value'):
            physical_activity_str = physical_activity.value
        else:
            physical_activity_str = str(physical_activity)
        
        if physical_activity_str not in ['low', 'moderate', 'high']:
            logger.error(f"Invalid physical activity: {physical_activity}")
            return False
        
        # Validate blood pressure relationship
        if patient_data['systolic_bp'] <= patient_data['diastolic_bp']:
            logger.error("Systolic BP must be greater than diastolic BP")
            return False
        
        return True

# Global preprocessor instance
preprocessor = PatientDataPreprocessor()

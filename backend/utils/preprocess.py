"""
Data preprocessing utilities for ML models
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

def preprocess_patient_data(patient_data: Dict[str, Any], disease: str) -> np.ndarray:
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
            features = extract_diabetes_features(patient_data)
        elif disease == 'heart':
            features = extract_heart_features(patient_data)
        elif disease == 'kidney':
            features = extract_kidney_features(patient_data)
        else:
            raise ValueError(f"Unknown disease: {disease}")
        
        # Convert to numpy array and reshape for model
        processed_data = np.array(features).reshape(1, -1)
        
        # Apply any additional preprocessing
        processed_data = apply_scaling(processed_data, disease)
        
        logger.info(f"Successfully preprocessed data for {disease} model")
        return processed_data
        
    except Exception as e:
        logger.error(f"Error preprocessing data for {disease}: {e}")
        raise

def extract_diabetes_features(patient_data: Dict[str, Any]) -> List[float]:
    """Extract features for diabetes prediction model"""
    
    # Base features for diabetes prediction
    features = [
        patient_data['age'],
        patient_data['bmi'],
        patient_data['glucose'],
        patient_data['hba1c'],
        # Calculate average blood pressure
        (patient_data['systolic_bp'] + patient_data['diastolic_bp']) / 2,
        patient_data['cholesterol']
    ]
    
    # Add derived features
    features.extend([
        # Glucose to HbA1c ratio
        patient_data['glucose'] / max(patient_data['hba1c'], 0.1),
        # BMI category indicator
        1.0 if patient_data['bmi'] > 25 else 0.0,
        # Age category
        1.0 if patient_data['age'] > 45 else 0.0
    ])
    
    return features

def extract_heart_features(patient_data: Dict[str, Any]) -> List[float]:
    """Extract features for heart disease prediction model"""
    
    # Base features for heart disease prediction
    features = [
        patient_data['age'],
        # Encode gender (male=1, female=0, other=0.5)
        1.0 if patient_data['gender'] == 'male' else (0.0 if patient_data['gender'] == 'female' else 0.5),
        patient_data['bmi'],
        # Blood pressure features
        patient_data['systolic_bp'],
        patient_data['diastolic_bp'],
        patient_data['cholesterol'],
        # Encode smoking status
        1.0 if patient_data['smoking_status'] == 'current' else 
        0.5 if patient_data['smoking_status'] == 'former' else 0.0,
        patient_data['heart_rate']
    ]
    
    # Add derived features
    features.extend([
        # Pulse pressure (systolic - diastolic)
        patient_data['systolic_bp'] - patient_data['diastolic_bp'],
        # Mean arterial pressure
        (patient_data['systolic_bp'] + 2 * patient_data['diastolic_bp']) / 3,
        # Age*BMI interaction
        patient_data['age'] * patient_data['bmi'] / 100,
        # Hypertension indicator
        1.0 if patient_data['systolic_bp'] > 140 or patient_data['diastolic_bp'] > 90 else 0.0
    ])
    
    return features

def extract_kidney_features(patient_data: Dict[str, Any]) -> List[float]:
    """Extract features for kidney disease prediction model"""
    
    # Base features for kidney disease prediction
    features = [
        patient_data['age'],
        patient_data['bmi'],
        patient_data['glucose'],
        patient_data['creatinine'],
        # Blood pressure
        patient_data['systolic_bp'],
        patient_data['diastolic_bp'],
        patient_data['heart_rate']
    ]
    
    # Add derived features
    features.extend([
        # Estimated GFR (simplified calculation)
        max(140 - patient_data['age'], 40) * max(patient_data['weight'] if 'weight' in patient_data else 70, 50) / (72 * patient_data['creatinine']),
        # Glucose to creatinine ratio
        patient_data['glucose'] / patient_data['creatinine'],
        # Blood pressure category
        2.0 if patient_data['systolic_bp'] > 160 else 
        1.0 if patient_data['systolic_bp'] > 140 else 0.0,
        # Age category for kidney risk
        2.0 if patient_data['age'] > 65 else 
        1.0 if patient_data['age'] > 45 else 0.0
    ])
    
    return features

def apply_scaling(data: np.ndarray, disease: str) -> np.ndarray:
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
                'age': {'min': 18, 'max': 80},
                'bmi': {'min': 15, 'max': 40},
                'glucose': {'min': 70, 'max': 200},
                'hba1c': {'min': 4, 'max': 10},
                'blood_pressure': {'min': 80, 'max': 180},
                'cholesterol': {'min': 150, 'max': 300}
            },
            'heart': {
                'age': {'min': 25, 'max': 85},
                'bmi': {'min': 18, 'max': 35},
                'systolic_bp': {'min': 90, 'max': 200},
                'diastolic_bp': {'min': 60, 'max': 120},
                'cholesterol': {'min': 150, 'max': 350},
                'heart_rate': {'min': 50, 'max': 120}
            },
            'kidney': {
                'age': {'min': 20, 'max': 80},
                'bmi': {'min': 16, 'max': 35},
                'glucose': {'min': 80, 'max': 250},
                'creatinine': {'min': 0.5, 'max': 3.0},
                'systolic_bp': {'min': 90, 'max': 180},
                'diastolic_bp': {'min': 60, 'max': 110},
                'heart_rate': {'min': 60, 'max': 100}
            }
        }
        
        params = scaling_params.get(disease, {})
        
        # Apply min-max scaling to each feature
        scaled_data = data.copy().flatten()
        
        if disease == 'diabetes':
            # Scale diabetes features
            feature_names = ['age', 'bmi', 'glucose', 'hba1c', 'blood_pressure', 'cholesterol', 
                            'glucose_hba1c_ratio', 'bmi_indicator', 'age_indicator']
            
            for i, feature in enumerate(feature_names):
                if i < len(scaled_data) and feature in params:
                    min_val, max_val = params[feature]['min'], params[feature]['max']
                    scaled_data[i] = (scaled_data[i] - min_val) / (max_val - min_val)
                    # Clip to [0, 1] range
                    scaled_data[i] = np.clip(scaled_data[i], 0, 1)
                    
        elif disease == 'heart':
            # Scale heart disease features
            feature_names = ['age', 'gender', 'bmi', 'systolic_bp', 'diastolic_bp', 'cholesterol', 
                            'smoking_status', 'heart_rate', 'pulse_pressure', 'mean_arterial_pressure', 
                            'age_bmi_interaction', 'hypertension_indicator']
            
            for i, feature in enumerate(feature_names):
                if i < len(scaled_data) and feature in params:
                    min_val, max_val = params[feature]['min'], params[feature]['max']
                    scaled_data[i] = (scaled_data[i] - min_val) / (max_val - min_val)
                    scaled_data[i] = np.clip(scaled_data[i], 0, 1)
                    
        elif disease == 'kidney':
            # Scale kidney disease features
            feature_names = ['age', 'bmi', 'glucose', 'creatinine', 'systolic_bp', 'diastolic_bp', 
                            'heart_rate', 'estimated_gfr', 'glucose_creatinine_ratio', 
                            'bp_category', 'age_category']
            
            for i, feature in enumerate(feature_names):
                if i < len(scaled_data) and feature in params:
                    min_val, max_val = params[feature]['min'], params[feature]['max']
                    scaled_data[i] = (scaled_data[i] - min_val) / (max_val - min_val)
                    scaled_data[i] = np.clip(scaled_data[i], 0, 1)
        
        return scaled_data.reshape(1, -1)
        
    except Exception as e:
        logger.error(f"Error applying scaling: {e}")
        # Return original data if scaling fails
        return data

def validate_input_data(patient_data: Dict[str, Any]) -> bool:
    """
    Validate patient input data
    
    Args:
        patient_data: Patient data dictionary
    
    Returns:
        True if valid, False otherwise
    """
    required_fields = [
        'age', 'gender', 'systolic_bp', 'diastolic_bp', 'heart_rate',
        'bmi', 'glucose', 'hba1c', 'cholesterol', 'creatinine', 'smoking_status'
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
    
    # Validate categorical fields
    if patient_data['gender'] not in ['male', 'female', 'other']:
        logger.error(f"Invalid gender: {patient_data['gender']}")
        return False
    
    if patient_data['smoking_status'] not in ['never', 'former', 'current']:
        logger.error(f"Invalid smoking status: {patient_data['smoking_status']}")
        return False
    
    # Validate blood pressure relationship
    if patient_data['systolic_bp'] <= patient_data['diastolic_bp']:
        logger.error("Systolic BP must be greater than diastolic BP")
        return False
    
    return True

def preprocess_batch(patient_data_list: List[Dict[str, Any]], disease: str) -> np.ndarray:
    """
    Preprocess multiple patient records for batch prediction
    
    Args:
        patient_data_list: List of patient data dictionaries
        disease: Target disease
    
    Returns:
        Batch of processed data
    """
    processed_batch = []
    
    for patient_data in patient_data_list:
        try:
            if validate_input_data(patient_data):
                processed = preprocess_patient_data(patient_data, disease)
                processed_batch.append(processed.flatten())
            else:
                logger.warning(f"Skipping invalid patient data: {patient_data}")
        except Exception as e:
            logger.error(f"Error processing patient data: {e}")
            continue
    
    if not processed_batch:
        raise ValueError("No valid patient data to process")
    
    return np.array(processed_batch)

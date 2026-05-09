"""
Model explainability utilities for feature importance analysis
"""

import numpy as np
import pandas as pd
from typing import List, Dict, Any, Tuple
import logging

logger = logging.getLogger(__name__)

# Feature name mappings for better readability
FEATURE_MAPPINGS = {
    'age': 'Age',
    'bmi': 'Body Mass Index',
    'glucose': 'Blood Glucose',
    'hba1c': 'HbA1c',
    'blood_pressure': 'Blood Pressure',
    'cholesterol': 'Total Cholesterol',
    'systolic_bp': 'Systolic BP',
    'diastolic_bp': 'Diastolic BP',
    'heart_rate': 'Heart Rate',
    'creatinine': 'Serum Creatinine',
    'gender': 'Gender',
    'smoking_status': 'Smoking Status',
    'pulse_pressure': 'Pulse Pressure',
    'mean_arterial_pressure': 'Mean Arterial Pressure',
    'estimated_gfr': 'Estimated GFR',
    'glucose_creatinine_ratio': 'Glucose/Creatinine Ratio'
}

def get_feature_importance(model, feature_names: List[str], processed_data: np.ndarray, 
                          patient_data: Dict[str, Any], top_n: int = 3) -> List[Dict[str, Any]]:
    """
    Get feature importance from model with patient-specific context
    
    Args:
        model: Trained ML model
        feature_names: List of feature names
        processed_data: Processed patient data
        patient_data: Original patient data
        top_n: Number of top features to return
    
    Returns:
        List of feature importance dictionaries
    """
    try:
        # Get feature importances from model
        if hasattr(model, 'feature_importances_'):
            importances = model.feature_importances_
        elif hasattr(model, 'coef_'):
            importances = np.abs(model.coef_[0])
        else:
            # Fallback: use SHAP-like approximation
            importances = calculate_approximate_importance(model, processed_data, feature_names)
        
        # Ensure importances match feature count
        if len(importances) != len(feature_names):
            logger.warning(f"Importance length ({len(importances)}) doesn't match feature count ({len(feature_names)})")
            min_len = min(len(importances), len(feature_names))
            importances = importances[:min_len]
            feature_names = feature_names[:min_len]
        
        # Normalize importances
        importances = normalize_importances(importances)
        
        # Create feature importance list
        feature_importance_list = []
        for i, (feature, importance) in enumerate(zip(feature_names, importances)):
            # Get patient-specific value
            patient_value = get_patient_feature_value(feature, patient_data)
            
            # Determine impact direction
            impact = determine_impact_direction(feature, patient_value, importance)
            
            # Get readable feature name
            readable_name = FEATURE_MAPPINGS.get(feature, feature.replace('_', ' ').title())
            
            feature_importance_list.append({
                'feature': readable_name,
                'importance': round(importance, 3),
                'impact': impact,
                'value': patient_value,
                'raw_feature': feature
            })
        
        # Sort by importance and get top features
        feature_importance_list.sort(key=lambda x: x['importance'], reverse=True)
        top_features = feature_importance_list[:top_n]
        
        logger.info(f"Generated top {len(top_features)} feature importances")
        return top_features
        
    except Exception as e:
        logger.error(f"Error getting feature importance: {e}")
        return []

def normalize_importances(importances: np.ndarray) -> np.ndarray:
    """
    Normalize feature importances to sum to 1
    
    Args:
        importances: Raw importance values
    
    Returns:
        Normalized importances
    """
    try:
        # Avoid division by zero
        if np.sum(importances) == 0:
            return np.ones_like(importances) / len(importances)
        
        # Normalize to sum to 1
        normalized = importances / np.sum(importances)
        
        # Ensure no negative values
        normalized = np.abs(normalized)
        
        # Renormalize
        return normalized / np.sum(normalized)
        
    except Exception as e:
        logger.error(f"Error normalizing importances: {e}")
        return np.ones_like(importances) / len(importances)

def get_patient_feature_value(feature: str, patient_data: Dict[str, Any]) -> Any:
    """
    Get patient-specific value for a feature
    
    Args:
        feature: Feature name
        patient_data: Patient data dictionary
    
    Returns:
        Patient value for the feature
    """
    try:
        # Direct mapping
        if feature in patient_data:
            return patient_data[feature]
        
        # Derived features
        feature_mappings = {
            'blood_pressure': (patient_data.get('systolic_bp', 0) + patient_data.get('diastolic_bp', 0)) / 2,
            'pulse_pressure': patient_data.get('systolic_bp', 0) - patient_data.get('diastolic_bp', 0),
            'mean_arterial_pressure': (patient_data.get('systolic_bp', 0) + 2 * patient_data.get('diastolic_bp', 0)) / 3,
            'glucose_creatinine_ratio': patient_data.get('glucose', 0) / max(patient_data.get('creatinine', 1), 0.1),
            'estimated_gfr': max(140 - patient_data.get('age', 50), 40) * 70 / (72 * max(patient_data.get('creatinine', 1), 0.1)),
            'glucose_hba1c_ratio': patient_data.get('glucose', 0) / max(patient_data.get('hba1c', 1), 0.1),
            'bmi_indicator': 1.0 if patient_data.get('bmi', 0) > 25 else 0.0,
            'age_indicator': 1.0 if patient_data.get('age', 0) > 45 else 0.0,
            'hypertension_indicator': 1.0 if patient_data.get('systolic_bp', 0) > 140 or patient_data.get('diastolic_bp', 0) > 90 else 0.0,
            'bp_category': 2.0 if patient_data.get('systolic_bp', 0) > 160 else 1.0 if patient_data.get('systolic_bp', 0) > 140 else 0.0,
            'age_category': 2.0 if patient_data.get('age', 0) > 65 else 1.0 if patient_data.get('age', 0) > 45 else 0.0,
            'age_bmi_interaction': patient_data.get('age', 0) * patient_data.get('bmi', 0) / 100,
            'gender': 1.0 if patient_data.get('gender') == 'male' else (0.0 if patient_data.get('gender') == 'female' else 0.5),
            'smoking_status': 1.0 if patient_data.get('smoking_status') == 'current' else 0.5 if patient_data.get('smoking_status') == 'former' else 0.0
        }
        
        return feature_mappings.get(feature, 'N/A')
        
    except Exception as e:
        logger.error(f"Error getting patient feature value for {feature}: {e}")
        return 'N/A'

def determine_impact_direction(feature: str, value: Any, importance: float) -> str:
    """
    Determine if a feature increases or decreases risk
    
    Args:
        feature: Feature name
        value: Feature value
        importance: Importance score
    
    Returns:
        Impact direction ('increase' or 'decrease')
    """
    try:
        # Define risk-increasing thresholds and conditions
        risk_increasing_conditions = {
            'age': lambda v: v > 45,
            'bmi': lambda v: v > 25,
            'glucose': lambda v: v > 100,
            'hba1c': lambda v: v > 5.7,
            'blood_pressure': lambda v: v > 120,
            'systolic_bp': lambda v: v > 130,
            'diastolic_bp': lambda v: v > 85,
            'cholesterol': lambda v: v > 200,
            'creatinine': lambda v: v > 1.2,
            'heart_rate': lambda v: v > 100 or v < 60,
            'smoking_status': lambda v: v == 'current',
            'gender': lambda v: v == 'male',  # Generally higher risk for males
            'pulse_pressure': lambda v: v > 50,
            'mean_arterial_pressure': lambda v: v > 100,
            'glucose_creatinine_ratio': lambda v: v > 100,
            'estimated_gfr': lambda v: v < 60,  # Lower GFR increases risk
            'bmi_indicator': lambda v: v > 0,
            'age_indicator': lambda v: v > 0,
            'hypertension_indicator': lambda v: v > 0,
            'bp_category': lambda v: v > 0,
            'age_category': lambda v: v > 0,
            'age_bmi_interaction': lambda v: v > 1000
        }
        
        # Check if value is risk-increasing
        condition = risk_increasing_conditions.get(feature, lambda v: False)
        
        try:
            if condition(value):
                return 'increase'
            else:
                return 'decrease'
        except:
            return 'neutral'
            
    except Exception as e:
        logger.error(f"Error determining impact direction for {feature}: {e}")
        return 'neutral'

def calculate_approximate_importance(model, data: np.ndarray, feature_names: List[str]) -> np.ndarray:
    """
    Calculate approximate feature importance using permutation-like approach
    
    Args:
        model: ML model
        data: Input data
        feature_names: Feature names
    
    Returns:
        Approximate importance scores
    """
    try:
        # Get baseline prediction
        baseline_pred = model.predict_proba(data)[0, 1]
        
        # Calculate importance by perturbing each feature
        importances = []
        
        for i in range(data.shape[1]):
            # Create perturbed data
            perturbed_data = data.copy()
            
            # Add noise to feature
            noise_std = np.std(perturbed_data[:, i]) * 0.1
            perturbed_data[:, i] += np.random.normal(0, noise_std)
            
            # Get perturbed prediction
            perturbed_pred = model.predict_proba(perturbed_data)[0, 1]
            
            # Importance is change in prediction
            importance = abs(baseline_pred - perturbed_pred)
            importances.append(importance)
        
        return np.array(importances)
        
    except Exception as e:
        logger.error(f"Error calculating approximate importance: {e}")
        return np.ones(len(feature_names)) / len(feature_names)

def generate_explanation_text(feature_importances: List[Dict[str, Any]], disease: str) -> str:
    """
    Generate human-readable explanation of feature importances
    
    Args:
        feature_importances: List of feature importance dictionaries
        disease: Disease name
    
    Returns:
        Explanation text
    """
    try:
        if not feature_importances:
            return f"Unable to determine specific risk factors for {disease}."
        
        top_feature = feature_importances[0]
        explanation = f"The most significant risk factor for {disease} is {top_feature['feature']} "
        
        if top_feature['impact'] == 'increase':
            explanation += f"with a value of {top_feature['value']} that increases risk. "
        else:
            explanation += f"with a value of {top_feature['value']} that is within normal range. "
        
        if len(feature_importances) > 1:
            second_feature = feature_importances[1]
            explanation += f"Other important factors include {second_feature['feature']} "
            explanation += f"({second_feature['impact']}ing risk) and "
            
            if len(feature_importances) > 2:
                third_feature = feature_importances[2]
                explanation += f"{third_feature['feature']} ({third_feature['impact']}ing risk)."
            else:
                explanation += "other clinical parameters."
        
        return explanation
        
    except Exception as e:
        logger.error(f"Error generating explanation text: {e}")
        return f"Risk factors for {disease} analysis incomplete."

def create_feature_importance_chart_data(feature_importances: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Create chart-ready data for feature importance visualization
    
    Args:
        feature_importances: List of feature importance dictionaries
    
    Returns:
        Chart data dictionary
    """
    try:
        chart_data = {
            'labels': [],
            'values': [],
            'colors': [],
            'impacts': []
        }
        
        for feature in feature_importances:
            chart_data['labels'].append(feature['feature'])
            chart_data['values'].append(feature['importance'])
            chart_data['impacts'].append(feature['impact'])
            
            # Assign colors based on impact
            if feature['impact'] == 'increase':
                chart_data['colors'].append('#ef4444')  # red
            elif feature['impact'] == 'decrease':
                chart_data['colors'].append('#22c55e')  # green
            else:
                chart_data['colors'].append('#6b7280')  # gray
        
        return chart_data
        
    except Exception as e:
        logger.error(f"Error creating chart data: {e}")
        return {'labels': [], 'values': [], 'colors': [], 'impacts': []}

def validate_feature_importance(feature_importances: List[Dict[str, Any]]) -> bool:
    """
    Validate feature importance data structure
    
    Args:
        feature_importances: List of feature importance dictionaries
    
    Returns:
        True if valid, False otherwise
    """
    required_keys = ['feature', 'importance', 'impact', 'value']
    
    for item in feature_importances:
        if not isinstance(item, dict):
            return False
        
        for key in required_keys:
            if key not in item:
                return False
        
        # Validate importance value
        if not isinstance(item['importance'], (int, float)) or not 0 <= item['importance'] <= 1:
            return False
        
        # Validate impact value
        if item['impact'] not in ['increase', 'decrease', 'neutral']:
            return False
    
    return True

"""
Risk classification and logic utilities
"""

import numpy as np
from typing import Tuple, Dict, List, Any
import logging

logger = logging.getLogger(__name__)

# Risk classification thresholds
RISK_THRESHOLDS = {
    'low': 0.35,
    'medium': 0.65,
    'high': 1.0
}

# Risk color mapping
RISK_COLORS = {
    'Low': 'green',
    'Medium': 'yellow', 
    'High': 'red'
}

def classify_risk(probability: float) -> Tuple[str, str]:
    """
    Classify risk level based on probability
    
    Args:
        probability: Risk probability (0-1)
    
    Returns:
        Tuple of (risk_level, color)
    """
    try:
        if probability < RISK_THRESHOLDS['low']:
            risk_level = 'Low'
        elif probability < RISK_THRESHOLDS['medium']:
            risk_level = 'Medium'
        else:
            risk_level = 'High'
        
        color = RISK_COLORS.get(risk_level, 'gray')
        
        logger.info(f"Risk classification: {probability:.3f} -> {risk_level} ({color})")
        
        return risk_level, color
        
    except Exception as e:
        logger.error(f"Error classifying risk: {e}")
        return 'Medium', 'yellow'

def get_risk_color(risk_level: str) -> str:
    """
    Get color code for risk level
    
    Args:
        risk_level: Risk level string
    
    Returns:
        Color code string
    """
    return RISK_COLORS.get(risk_level, 'gray')

def calculate_overall_risk(risk_probabilities: Dict[str, float]) -> Tuple[float, str, str]:
    """
    Calculate overall risk from multiple disease probabilities
    
    Args:
        risk_probabilities: Dictionary of disease probabilities
    
    Returns:
        Tuple of (overall_probability, risk_level, color)
    """
    try:
        # Weight different diseases differently
        weights = {
            'diabetes': 0.3,
            'heart': 0.4,
            'kidney': 0.3
        }
        
        # Calculate weighted average
        weighted_sum = 0
        total_weight = 0
        
        for disease, prob in risk_probabilities.items():
            if disease in weights:
                weighted_sum += prob * weights[disease]
                total_weight += weights[disease]
        
        if total_weight > 0:
            overall_probability = weighted_sum / total_weight
        else:
            overall_probability = np.mean(list(risk_probabilities.values()))
        
        # Classify overall risk
        risk_level, color = classify_risk(overall_probability)
        
        logger.info(f"Overall risk: {overall_probability:.3f} -> {risk_level}")
        
        return overall_probability, risk_level, color
        
    except Exception as e:
        logger.error(f"Error calculating overall risk: {e}")
        return 0.5, 'Medium', 'yellow'

def assess_risk_trend(current_risk: float, historical_risks: List[float]) -> str:
    """
    Assess risk trend based on historical data
    
    Args:
        current_risk: Current risk probability
        historical_risks: List of historical risk values
    
    Returns:
        Trend string ('improving', 'stable', 'worsening')
    """
    try:
        if len(historical_risks) < 2:
            return 'stable'
        
        # Calculate trend
        recent_avg = np.mean(historical_risks[-3:]) if len(historical_risks) >= 3 else historical_risks[-1]
        older_avg = np.mean(historical_risks[-6:-3]) if len(historical_risks) >= 6 else historical_risks[0]
        
        change = current_risk - recent_avg
        trend_change = recent_avg - older_avg
        
        # Determine trend
        if abs(change) < 0.05 and abs(trend_change) < 0.05:
            return 'stable'
        elif change < -0.05 and trend_change < -0.05:
            return 'improving'
        else:
            return 'worsening'
            
    except Exception as e:
        logger.error(f"Error assessing risk trend: {e}")
        return 'stable'

def get_risk_factors_analysis(patient_data: Dict[str, Any], risk_probabilities: Dict[str, float]) -> Dict[str, List[str]]:
    """
    Analyze key risk factors based on patient data and predictions
    
    Args:
        patient_data: Patient demographic and clinical data
        risk_probabilities: Disease risk probabilities
    
    Returns:
        Dictionary of risk factors by disease
    """
    risk_factors = {
        'diabetes': [],
        'heart': [],
        'kidney': [],
        'general': []
    }
    
    try:
        # Diabetes risk factors
        if patient_data['glucose'] > 126:
            risk_factors['diabetes'].append("Elevated fasting glucose")
        if patient_data['hba1c'] > 6.5:
            risk_factors['diabetes'].append("High HbA1c levels")
        if patient_data['bmi'] > 30:
            risk_factors['diabetes'].append("Obesity (BMI > 30)")
        if patient_data['age'] > 45:
            risk_factors['diabetes'].append("Age > 45 years")
        
        # Heart disease risk factors
        if patient_data['systolic_bp'] > 140 or patient_data['diastolic_bp'] > 90:
            risk_factors['heart'].append("Hypertension")
        if patient_data['cholesterol'] > 240:
            risk_factors['heart'].append("High cholesterol")
        if patient_data['smoking_status'] == 'current':
            risk_factors['heart'].append("Current smoker")
        if patient_data['bmi'] > 25:
            risk_factors['heart'].append("Overweight")
        if patient_data['age'] > 55:
            risk_factors['heart'].append("Age > 55 years")
        
        # Kidney disease risk factors
        if patient_data['creatinine'] > 1.3:
            risk_factors['kidney'].append("Elevated creatinine")
        if patient_data['systolic_bp'] > 130:
            risk_factors['kidney'].append("High blood pressure")
        if patient_data['glucose'] > 140:
            risk_factors['kidney'].append("High glucose levels")
        if patient_data['age'] > 60:
            risk_factors['kidney'].append("Age > 60 years")
        
        # General risk factors
        if patient_data['bmi'] > 30:
            risk_factors['general'].append("Obesity")
        if patient_data['age'] > 65:
            risk_factors['general'].append("Advanced age")
        if patient_data['smoking_status'] == 'current':
            risk_factors['general'].append("Smoking")
        
        # Add high risk indicators based on predictions
        for disease, prob in risk_probabilities.items():
            if prob > 0.7:
                risk_factors[disease].append(f"High {disease} risk probability")
        
        return risk_factors
        
    except Exception as e:
        logger.error(f"Error analyzing risk factors: {e}")
        return {'diabetes': [], 'heart': [], 'kidney': [], 'general': []}

def get_risk_recommendations(risk_factors: Dict[str, List[str]], risk_levels: Dict[str, str]) -> List[str]:
    """
    Generate personalized recommendations based on risk factors and levels
    
    Args:
        risk_factors: Dictionary of risk factors by disease
        risk_levels: Dictionary of risk levels by disease
    
    Returns:
        List of personalized recommendations
    """
    recommendations = []
    
    try:
        # Diabetes recommendations
        if risk_levels.get('diabetes') == 'High':
            recommendations.append("Immediate consultation with endocrinologist recommended")
            recommendations.append("Implement strict blood glucose monitoring protocol")
        elif 'Elevated fasting glucose' in risk_factors['diabetes']:
            recommendations.append("Monitor blood glucose levels regularly")
            recommendations.append("Consider dietary modifications to reduce glucose intake")
        
        # Heart disease recommendations
        if risk_levels.get('heart') == 'High':
            recommendations.append("Cardiovascular assessment required within 2 weeks")
            recommendations.append("Begin low-impact exercise program under medical supervision")
        elif 'Hypertension' in risk_factors['heart']:
            recommendations.append("Regular blood pressure monitoring")
            recommendations.append("Reduce sodium intake and maintain healthy weight")
        
        # Kidney disease recommendations
        if risk_levels.get('kidney') == 'High':
            recommendations.append("Nephrology consultation recommended")
            recommendations.append("Monitor fluid intake and kidney function regularly")
        
        # Lifestyle recommendations
        if 'Obesity' in risk_factors['general']:
            recommendations.append("Weight management program recommended")
            recommendations.append("Consult nutritionist for personalized diet plan")
        
        if 'Smoking' in risk_factors['general']:
            recommendations.append("Smoking cessation program strongly recommended")
            recommendations.append("Consider nicotine replacement therapy")
        
        # General health recommendations
        recommendations.append("Regular health screenings and follow-up appointments")
        recommendations.append("Maintain healthy lifestyle with balanced diet and regular exercise")
        
        # Limit to top recommendations
        return recommendations[:6]
        
    except Exception as e:
        logger.error(f"Error generating recommendations: {e}")
        return ["Consult healthcare provider for personalized recommendations"]

def calculate_risk_score(probability: float) -> int:
    """
    Convert probability to 0-100 risk score
    
    Args:
        probability: Risk probability (0-1)
    
    Returns:
        Risk score (0-100)
    """
    try:
        score = int(probability * 100)
        return max(0, min(100, score))
    except Exception as e:
        logger.error(f"Error calculating risk score: {e}")
        return 50

def get_risk_category_description(risk_level: str) -> str:
    """
    Get descriptive text for risk level
    
    Args:
        risk_level: Risk level string
    
    Returns:
        Description string
    """
    descriptions = {
        'Low': "Your risk factors are well-controlled. Continue maintaining healthy lifestyle habits.",
        'Medium': "You have some risk factors that require attention. Consider lifestyle modifications and regular monitoring.",
        'High': "You have significant risk factors that require immediate medical attention and intervention."
    }
    
    return descriptions.get(risk_level, "Risk level assessment incomplete.")

def validate_risk_probability(probability: float) -> bool:
    """
    Validate risk probability is within valid range
    
    Args:
        probability: Risk probability to validate
    
    Returns:
        True if valid, False otherwise
    """
    return isinstance(probability, (int, float)) and 0 <= probability <= 1

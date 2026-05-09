"""
Risk classification and analysis service
"""

import numpy as np
import logging
from typing import Dict, Any, Tuple, List
from utils.config import get_settings

logger = logging.getLogger(__name__)

class RiskService:
    """Service for risk classification and analysis"""
    
    def __init__(self):
        self.settings = get_settings()
    
    def classify_risk(self, probability: float) -> Tuple[str, str]:
        """
        Classify risk level based on probability
        
        Args:
            probability: Risk probability (0-1)
        
        Returns:
            Tuple of (risk_level, color)
        """
        try:
            thresholds = self.settings.RISK_THRESHOLDS
            colors = self.settings.RISK_COLORS
            
            if probability < thresholds['low']:
                risk_level = 'Low'
            elif probability < thresholds['medium']:
                risk_level = 'Medium'
            else:
                risk_level = 'High'
            
            color = colors.get(risk_level, 'gray')
            
            logger.debug(f"Risk classification: {probability:.3f} -> {risk_level} ({color})")
            
            return risk_level, color
            
        except Exception as e:
            logger.error(f"Error classifying risk: {e}")
            return 'Medium', 'yellow'
    
    def calculate_overall_risk_score(self, disease_predictions: Dict[str, Dict[str, Any]]) -> int:
        """
        Calculate overall risk score (0-100) from disease predictions
        
        Args:
            disease_predictions: Dictionary of disease predictions
        
        Returns:
            Overall risk score (0-100)
        """
        try:
            # Weight different diseases differently
            disease_weights = {
                'diabetes': 0.3,
                'heart': 0.4,
                'kidney': 0.3
            }
            
            weighted_sum = 0
            total_weight = 0
            
            for disease, prediction in disease_predictions.items():
                if 'probability' in prediction:
                    weight = disease_weights.get(disease, 0.33)
                    probability = prediction['probability']
                    weighted_sum += probability * weight
                    total_weight += weight
            
            if total_weight > 0:
                overall_probability = weighted_sum / total_weight
            else:
                overall_probability = np.mean([pred.get('probability', 0.5) for pred in disease_predictions.values()])
            
            # Convert to 0-100 scale
            risk_score = int(overall_probability * 100)
            risk_score = max(0, min(100, risk_score))
            
            logger.debug(f"Overall risk score: {risk_score}")
            return risk_score
            
        except Exception as e:
            logger.error(f"Error calculating overall risk score: {e}")
            return 50
    
    def get_risk_trend(self, current_score: int, historical_scores: List[int]) -> str:
        """
        Analyze risk trend based on historical data
        
        Args:
            current_score: Current risk score
            historical_scores: List of historical risk scores
        
        Returns:
            Trend string ('improving', 'stable', 'worsening')
        """
        try:
            if len(historical_scores) < 2:
                return 'stable'
            
            # Calculate trend
            recent_avg = np.mean(historical_scores[-3:]) if len(historical_scores) >= 3 else historical_scores[-1]
            older_avg = np.mean(historical_scores[-6:-3]) if len(historical_scores) >= 6 else historical_scores[0]
            
            current_trend = current_score - recent_avg
            historical_trend = recent_avg - older_avg
            
            # Determine trend
            if abs(current_trend) < 5 and abs(historical_trend) < 5:
                return 'stable'
            elif current_trend < -5 and historical_trend < -5:
                return 'improving'
            else:
                return 'worsening'
                
        except Exception as e:
            logger.error(f"Error analyzing risk trend: {e}")
            return 'stable'
    
    def get_risk_factors_analysis(self, patient_data: Dict[str, Any], predictions: Dict[str, Dict[str, Any]]) -> Dict[str, List[str]]:
        """
        Analyze key risk factors based on patient data and predictions
        
        Args:
            patient_data: Patient demographic and clinical data
            predictions: Disease predictions
        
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
            if patient_data['physical_activity'] == 'low':
                risk_factors['general'].append("Sedentary lifestyle")
            
            # Add high risk indicators based on predictions
            for disease, pred in predictions.items():
                if pred.get('probability', 0) > 0.7:
                    risk_factors[disease].append(f"High {disease} risk probability")
            
            return risk_factors
            
        except Exception as e:
            logger.error(f"Error analyzing risk factors: {e}")
            return {'diabetes': [], 'heart': [], 'kidney': [], 'general': []}
    
    def get_risk_category_description(self, risk_level: str) -> str:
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
    
    def calculate_risk_percentiles(self, risk_score: int, population_data: List[int] = None) -> Dict[str, Any]:
        """
        Calculate risk percentiles compared to population
        
        Args:
            risk_score: Individual's risk score
            population_data: List of population risk scores (optional)
        
        Returns:
            Dictionary with percentile information
        """
        try:
            if not population_data:
                # Use mock population data for demonstration
                population_data = np.random.normal(40, 20, 10000).clip(0, 100).astype(int)
            
            # Calculate percentiles
            percentile = np.percentile(population_data, risk_score)
            
            # Determine risk category relative to population
            if risk_score < np.percentile(population_data, 25):
                category = "Lower than average"
            elif risk_score < np.percentile(population_data, 75):
                category = "Average"
            else:
                category = "Higher than average"
            
            return {
                'risk_score': risk_score,
                'percentile': int(percentile),
                'category': category,
                'population_mean': int(np.mean(population_data)),
                'population_median': int(np.median(population_data))
            }
            
        except Exception as e:
            logger.error(f"Error calculating risk percentiles: {e}")
            return {
                'risk_score': risk_score,
                'percentile': 50,
                'category': 'Average',
                'error': str(e)
            }
    
    def validate_risk_probability(self, probability: float) -> bool:
        """
        Validate risk probability is within valid range
        
        Args:
            probability: Risk probability to validate
        
        Returns:
            True if valid, False otherwise
        """
        return isinstance(probability, (int, float)) and 0 <= probability <= 1
    
    def get_risk_color_code(self, risk_level: str) -> str:
        """
        Get color code for risk level
        
        Args:
            risk_level: Risk level string
        
        Returns:
            Color code string
        """
        colors = self.settings.RISK_COLORS
        return colors.get(risk_level, 'gray')

# Global risk service instance
risk_service = RiskService()

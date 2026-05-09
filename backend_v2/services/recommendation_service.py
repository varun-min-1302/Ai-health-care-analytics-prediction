"""
Recommendation service for personalized clinical advice
"""

import logging
from typing import List, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class RecommendationService:
    """Service for generating personalized clinical recommendations"""
    
    def __init__(self):
        self.recommendation_templates = {
            'diabetes': {
                'high': [
                    "Immediate consultation with endocrinologist recommended",
                    "Implement strict blood glucose monitoring protocol",
                    "Consider medication adjustment under medical supervision",
                    "Reduce carbohydrate intake and focus on low-glycemic foods",
                    "Engage in regular physical activity (150 minutes/week)"
                ],
                'medium': [
                    "Monitor blood glucose levels regularly",
                    "Consider dietary modifications to reduce glucose intake",
                    "Schedule follow-up appointment with healthcare provider",
                    "Increase physical activity to improve insulin sensitivity",
                    "Consider HbA1c testing every 3 months"
                ],
                'low': [
                    "Maintain current healthy lifestyle habits",
                    "Continue regular blood glucose monitoring",
                    "Schedule annual diabetes screening",
                    "Maintain healthy weight and diet",
                    "Stay physically active"
                ]
            },
            'heart': {
                'high': [
                    "Cardiovascular assessment required within 2 weeks",
                    "Begin low-impact exercise program under medical supervision",
                    "Consider cardiology consultation for further evaluation",
                    "Implement heart-healthy diet (low sodium, low saturated fat)",
                    "Monitor blood pressure daily and keep a log"
                ],
                'medium': [
                    "Regular blood pressure monitoring",
                    "Reduce sodium intake and maintain healthy weight",
                    "Engage in cardiovascular exercise (30 minutes, 5 days/week)",
                    "Consider cholesterol management through diet and exercise",
                    "Schedule annual cardiac check-up"
                ],
                'low': [
                    "Continue heart-healthy lifestyle",
                    "Regular cardiovascular exercise",
                    "Maintain healthy blood pressure and cholesterol levels",
                    "Annual cardiac risk assessment",
                    "Continue balanced diet and regular physical activity"
                ]
            },
            'kidney': {
                'high': [
                    "Nephrology consultation recommended urgently",
                    "Monitor fluid intake and kidney function regularly",
                    "Restrict protein and sodium intake under medical guidance",
                    "Avoid nephrotoxic medications",
                    "Frequent monitoring of creatinine and GFR levels"
                ],
                'medium': [
                    "Regular kidney function monitoring",
                    "Maintain adequate hydration",
                    "Control blood pressure to protect kidney function",
                    "Avoid excessive protein intake",
                    "Monitor medication effects on kidney function"
                ],
                'low': [
                    "Maintain healthy lifestyle for kidney protection",
                    "Stay well hydrated",
                    "Regular blood pressure monitoring",
                    "Annual kidney function tests",
                    "Avoid overuse of NSAIDs and other nephrotoxic drugs"
                ]
            }
        }
        
        self.lifestyle_recommendations = {
            'smoking': {
                'current': [
                    "Smoking cessation program strongly recommended",
                    "Consider nicotine replacement therapy",
                    "Join smoking cessation support group",
                    "Avoid secondhand smoke exposure",
                    "Set quit date and prepare cessation plan"
                ],
                'former': [
                    "Maintain smoke-free lifestyle",
                    "Avoid relapse triggers",
                    "Seek support if cravings occur",
                    "Celebrate smoke-free milestones",
                    "Consider counseling for long-term success"
                ],
                'never': [
                    "Continue tobacco-free lifestyle",
                    "Avoid exposure to secondhand smoke",
                    "Educate others about smoking risks",
                    "Support smoke-free policies"
                ]
            },
            'physical_activity': {
                'low': [
                    "Start with 10-15 minute daily walks",
                    "Gradually increase activity duration",
                    "Consider low-impact exercises (swimming, cycling)",
                    "Set realistic activity goals",
                    "Find enjoyable physical activities"
                ],
                'moderate': [
                    "Maintain current activity level",
                    "Add strength training 2 days/week",
                    "Include flexibility and balance exercises",
                    "Vary workout routine to prevent boredom",
                    "Consider group fitness classes"
                ],
                'high': [
                    "Maintain excellent activity level",
                    "Focus on recovery and injury prevention",
                    "Consider advanced training techniques",
                    "Monitor for overtraining signs",
                    "Include cross-training activities"
                ]
            },
            'weight_management': {
                'obese': [
                    "Comprehensive weight management program recommended",
                    "Consult nutritionist for personalized diet plan",
                    "Set realistic weight loss goals (5-10% of body weight)",
                    "Consider medical weight management programs",
                    "Monitor progress weekly and adjust plan accordingly"
                ],
                'overweight': [
                    "Weight management program recommended",
                    "Focus on portion control and balanced nutrition",
                    "Increase physical activity to 300 minutes/week",
                    "Consider professional dietary counseling",
                    "Monitor weight weekly and adjust lifestyle"
                ],
                'normal': [
                    "Maintain current healthy weight",
                    "Continue balanced diet and regular exercise",
                    "Monitor weight regularly",
                    "Focus on muscle maintenance and metabolic health"
                ]
            }
        }
    
    def generate_recommendations(self, patient_data: Dict[str, Any], predictions: Dict[str, Dict[str, Any]], risk_factors: Dict[str, List[str]]) -> List[str]:
        """
        Generate personalized recommendations based on predictions and risk factors
        
        Args:
            patient_data: Patient clinical data
            predictions: Disease risk predictions
            risk_factors: Identified risk factors
        
        Returns:
            List of personalized recommendations
        """
        try:
            recommendations = []
            
            # Disease-specific recommendations based on risk levels
            for disease, prediction in predictions.items():
                risk_level = prediction.get('risk_level', 'Low')
                disease_recs = self.recommendation_templates.get(disease, {}).get(risk_level.lower(), [])
                recommendations.extend(disease_recs)
            
            # Lifestyle recommendations based on patient data
            lifestyle_recs = self._get_lifestyle_recommendations(patient_data)
            recommendations.extend(lifestyle_recs)
            
            # Risk factor specific recommendations
            factor_recs = self._get_risk_factor_recommendations(risk_factors)
            recommendations.extend(factor_recs)
            
            # General health recommendations
            general_recs = self._get_general_health_recommendations(patient_data, predictions)
            recommendations.extend(general_recs)
            
            # Remove duplicates and limit to top recommendations
            unique_recommendations = list(dict.fromkeys(recommendations))  # Remove duplicates while preserving order
            top_recommendations = unique_recommendations[:8]  # Limit to top 8
            
            logger.info(f"Generated {len(top_recommendations)} personalized recommendations")
            return top_recommendations
            
        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            return ["Consult healthcare provider for personalized recommendations"]
    
    def _get_lifestyle_recommendations(self, patient_data: Dict[str, Any]) -> List[str]:
        """Get lifestyle-based recommendations"""
        recommendations = []
        
        try:
            # Smoking recommendations
            smoking_status = patient_data.get('smoking_status', 'never')
            smoking_recs = self.lifestyle_recommendations['smoking'].get(smoking_status, [])
            recommendations.extend(smoking_recs[:2])  # Limit to top 2
            
            # Physical activity recommendations
            activity_level = patient_data.get('physical_activity', 'moderate')
            activity_recs = self.lifestyle_recommendations['physical_activity'].get(activity_level, [])
            recommendations.extend(activity_recs[:2])  # Limit to top 2
            
            # Weight management recommendations
            bmi = patient_data.get('bmi', 0)
            if bmi > 30:
                weight_recs = self.lifestyle_recommendations['weight_management']['obese']
            elif bmi > 25:
                weight_recs = self.lifestyle_recommendations['weight_management']['overweight']
            else:
                weight_recs = self.lifestyle_recommendations['weight_management']['normal']
            
            recommendations.extend(weight_recs[:2])  # Limit to top 2
            
        except Exception as e:
            logger.error(f"Error getting lifestyle recommendations: {e}")
        
        return recommendations
    
    def _get_risk_factor_recommendations(self, risk_factors: Dict[str, List[str]]) -> List[str]:
        """Get recommendations based on specific risk factors"""
        recommendations = []
        
        try:
            # Diabetes-specific risk factors
            diabetes_factors = risk_factors.get('diabetes', [])
            if 'Elevated fasting glucose' in diabetes_factors:
                recommendations.append("Implement glucose-lowering dietary modifications")
            if 'High HbA1c levels' in diabetes_factors:
                recommendations.append("Intensify blood glucose monitoring and medication adherence")
            
            # Heart-specific risk factors
            heart_factors = risk_factors.get('heart', [])
            if 'Hypertension' in heart_factors:
                recommendations.append("Implement DASH diet for blood pressure control")
            if 'High cholesterol' in heart_factors:
                recommendations.append("Adopt heart-healthy diet low in saturated fats")
            
            # Kidney-specific risk factors
            kidney_factors = risk_factors.get('kidney', [])
            if 'Elevated creatinine' in kidney_factors:
                recommendations.append("Limit protein and sodium intake under medical guidance")
            if 'High blood pressure' in kidney_factors:
                recommendations.append("Strict blood pressure control to protect kidney function")
            
            # General risk factors
            general_factors = risk_factors.get('general', [])
            if 'Obesity' in general_factors:
                recommendations.append("Enroll in structured weight management program")
            if 'Advanced age' in general_factors:
                recommendations.append("Increase frequency of health screenings and monitoring")
            
        except Exception as e:
            logger.error(f"Error getting risk factor recommendations: {e}")
        
        return recommendations
    
    def _get_general_health_recommendations(self, patient_data: Dict[str, Any], predictions: Dict[str, Dict[str, Any]]) -> List[str]:
        """Get general health recommendations"""
        recommendations = []
        
        try:
            # Age-based recommendations
            age = patient_data.get('age', 0)
            if age > 65:
                recommendations.append("Schedule comprehensive geriatric assessment annually")
                recommendations.append("Ensure vaccination status is up to date")
            elif age > 45:
                recommendations.append("Increase frequency of preventive health screenings")
            
            # Overall risk-based recommendations
            high_risk_count = sum(1 for pred in predictions.values() if pred.get('risk_level') == 'High')
            if high_risk_count >= 2:
                recommendations.append("Consider comprehensive health evaluation by multidisciplinary team")
                recommendations.append("Implement intensive lifestyle modification program")
            
            # Gender-specific recommendations
            gender = patient_data.get('gender', 'other')
            if gender == 'female':
                recommendations.append("Consider women's health screening guidelines")
            elif gender == 'male':
                recommendations.append("Follow men's health screening recommendations")
            
            # General wellness recommendations
            recommendations.append("Maintain regular follow-up appointments with healthcare provider")
            recommendations.append("Keep a personal health journal to track symptoms and progress")
            recommendations.append("Ensure adequate sleep (7-9 hours per night) for optimal health")
            
        except Exception as e:
            logger.error(f"Error getting general health recommendations: {e}")
        
        return recommendations
    
    def get_recommendations_by_category(self, recommendations: List[str]) -> Dict[str, List[str]]:
        """
        Categorize recommendations by type
        
        Args:
            recommendations: List of recommendation strings
        
        Returns:
            Dictionary with categorized recommendations
        """
        categories = {
            'medication': [],
            'diet': [],
            'exercise': [],
            'monitoring': [],
            'lifestyle': [],
            'consultation': [],
            'general': []
        }
        
        try:
            for rec in recommendations:
                rec_lower = rec.lower()
                
                if any(keyword in rec_lower for keyword in ['medication', 'drug', 'pharmaceutical']):
                    categories['medication'].append(rec)
                elif any(keyword in rec_lower for keyword in ['diet', 'nutrition', 'food', 'eat', 'carbohydrate', 'protein', 'sodium']):
                    categories['diet'].append(rec)
                elif any(keyword in rec_lower for keyword in ['exercise', 'physical activity', 'workout', 'fitness']):
                    categories['exercise'].append(rec)
                elif any(keyword in rec_lower for keyword in ['monitor', 'check', 'test', 'screening', 'log']):
                    categories['monitoring'].append(rec)
                elif any(keyword in rec_lower for keyword in ['smoking', 'alcohol', 'sleep', 'stress']):
                    categories['lifestyle'].append(rec)
                elif any(keyword in rec_lower for keyword in ['consult', 'appointment', 'doctor', 'specialist', 'provider']):
                    categories['consultation'].append(rec)
                else:
                    categories['general'].append(rec)
            
        except Exception as e:
            logger.error(f"Error categorizing recommendations: {e}")
        
        return categories
    
    def generate_recommendation_summary(self, recommendations: List[str]) -> str:
        """
        Generate a summary of recommendations
        
        Args:
            recommendations: List of recommendation strings
        
        Returns:
            Summary text
        """
        try:
            if not recommendations:
                return "No specific recommendations at this time. Continue current health management plan."
            
            categories = self.get_recommendations_by_category(recommendations)
            
            summary_parts = []
            
            if categories['medication']:
                summary_parts.append(f"Medication management: {len(categories['medication'])} recommendation(s)")
            
            if categories['diet']:
                summary_parts.append(f"Dietary modifications: {len(categories['diet'])} recommendation(s)")
            
            if categories['exercise']:
                summary_parts.append(f"Physical activity: {len(categories['exercise'])} recommendation(s)")
            
            if categories['monitoring']:
                summary_parts.append(f"Health monitoring: {len(categories['monitoring'])} recommendation(s)")
            
            if categories['consultation']:
                summary_parts.append(f"Medical consultations: {len(categories['consultation'])} recommendation(s)")
            
            if categories['lifestyle']:
                summary_parts.append(f"Lifestyle changes: {len(categories['lifestyle'])} recommendation(s)")
            
            summary = f"Based on your risk assessment, we recommend: " + "; ".join(summary_parts) + "."
            
            return summary
            
        except Exception as e:
            logger.error(f"Error generating recommendation summary: {e}")
            return "Personalized recommendations available. Please review detailed recommendations."

# Global recommendation service instance
recommendation_service = RecommendationService()

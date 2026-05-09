"""
Prediction service for disease risk analysis
"""

import numpy as np
import logging
from typing import Dict, Any, Tuple
from models.loader import ModelLoader
from utils.preprocessing import preprocessor
from utils.config import get_settings

logger = logging.getLogger(__name__)

class PredictionService:
    """Service for disease risk prediction"""
    
    def __init__(self):
        self.model_loader = ModelLoader.get_instance()
        self.settings = get_settings()
        self.preprocessor = preprocessor
    
    async def predict_all_diseases(self, patient_data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        """
        Predict risk for all diseases
        
        Args:
            patient_data: Patient clinical data
        
        Returns:
            Dictionary with predictions for all diseases
        """
        try:
            # Validate input data
            if not self.preprocessor.validate_input_data(patient_data):
                raise ValueError("Invalid patient data")
            
            predictions = {}
            
            # Predict for each disease
            for disease in ['diabetes', 'heart', 'kidney']:
                try:
                    prediction = await self.predict_single_disease(patient_data, disease)
                    predictions[disease] = prediction
                    logger.debug(f"Successfully predicted {disease} risk")
                except Exception as e:
                    logger.error(f"Error predicting {disease}: {e}")
                    # Provide fallback prediction
                    predictions[disease] = {
                        'probability': 0.5,
                        'error': str(e)
                    }
            
            return predictions
            
        except Exception as e:
            logger.error(f"Error in predict_all_diseases: {e}")
            raise
    
    async def predict_single_disease(self, patient_data: Dict[str, Any], disease: str) -> Dict[str, Any]:
        """
        Predict risk for a single disease
        
        Args:
            patient_data: Patient clinical data
            disease: Target disease ('diabetes', 'heart', 'kidney')
        
        Returns:
            Dictionary with prediction result
        """
        try:
            # Get the appropriate model
            model = self.model_loader.get_model(disease)
            
            # Preprocess the data
            processed_data = self.preprocessor.preprocess(patient_data, disease)
            
            # Make prediction
            if hasattr(model, 'predict_proba'):
                probabilities = model.predict_proba(processed_data)
                probability = float(probabilities[0][1])  # Probability of positive class
            else:
                # Fallback to predict if predict_proba not available
                prediction = model.predict(processed_data)
                probability = float(prediction[0])
            
            # Ensure probability is in valid range
            probability = max(0.0, min(1.0, probability))
            
            result = {
                'disease': disease,
                'probability': round(probability, 4),
                'confidence': self._calculate_confidence(probability)
            }
            
            logger.debug(f"Predicted {disease} probability: {probability:.4f}")
            return result
            
        except Exception as e:
            logger.error(f"Error predicting {disease}: {e}")
            raise
    
    def _calculate_confidence(self, probability: float) -> str:
        """
        Calculate confidence level based on probability
        
        Args:
            probability: Predicted probability
        
        Returns:
            Confidence level string
        """
        if probability < 0.3 or probability > 0.7:
            return "high"
        elif probability < 0.4 or probability > 0.6:
            return "medium"
        else:
            return "low"
    
    async def predict_batch(self, patient_data_list: list, disease: str) -> list:
        """
        Predict risk for multiple patients (batch processing)
        
        Args:
            patient_data_list: List of patient data dictionaries
            disease: Target disease
        
        Returns:
            List of prediction results
        """
        try:
            model = self.model_loader.get_model(disease)
            results = []
            
            # Preprocess all data
            processed_data_list = []
            valid_indices = []
            
            for i, patient_data in enumerate(patient_data_list):
                try:
                    if self.preprocessor.validate_input_data(patient_data):
                        processed_data = self.preprocessor.preprocess(patient_data, disease)
                        processed_data_list.append(processed_data.flatten())
                        valid_indices.append(i)
                    else:
                        logger.warning(f"Skipping invalid patient data at index {i}")
                        results.append({'error': 'Invalid data', 'index': i})
                except Exception as e:
                    logger.error(f"Error processing patient at index {i}: {e}")
                    results.append({'error': str(e), 'index': i})
            
            if processed_data_list:
                # Batch prediction
                batch_data = np.array(processed_data_list)
                
                if hasattr(model, 'predict_proba'):
                    probabilities = model.predict_proba(batch_data)
                    predictions = probabilities[:, 1]  # Probability of positive class
                else:
                    predictions = model.predict(batch_data)
                
                # Create results
                for i, (idx, prob) in enumerate(zip(valid_indices, predictions)):
                    results.append({
                        'index': idx,
                        'probability': float(prob),
                        'confidence': self._calculate_confidence(float(prob))
                    })
            
            return results
            
        except Exception as e:
            logger.error(f"Error in batch prediction: {e}")
            raise
    
    def get_model_info(self, disease: str) -> Dict[str, Any]:
        """
        Get information about the prediction model
        
        Args:
            disease: Disease name
        
        Returns:
            Model information dictionary
        """
        try:
            return self.model_loader.get_model_info(disease)
        except Exception as e:
            logger.error(f"Error getting model info for {disease}: {e}")
            return {'error': str(e)}
    
    def validate_prediction_input(self, patient_data: Dict[str, Any]) -> Tuple[bool, list]:
        """
        Validate prediction input data
        
        Args:
            patient_data: Patient data dictionary
        
        Returns:
            Tuple of (is_valid, error_messages)
        """
        errors = []
        
        try:
            # Basic validation
            if not patient_data:
                errors.append("Patient data is empty")
                return False, errors
            
            # Use preprocessor validation
            if not self.preprocessor.validate_input_data(patient_data):
                errors.append("Invalid patient data format or values")
            
            # Check for extreme values that might indicate data entry errors
            extreme_checks = {
                'age': (patient_data.get('age', 0), lambda x: x > 120, "Age seems unrealistic (>120)"),
                'systolic_bp': (patient_data.get('systolic_bp', 0), lambda x: x > 250, "Systolic BP seems extremely high (>250)"),
                'glucose': (patient_data.get('glucose', 0), lambda x: x > 500, "Glucose seems extremely high (>500)"),
                'creatinine': (patient_data.get('creatinine', 0), lambda x: x > 10, "Creatinine seems extremely high (>10)")
            }
            
            for field, (value, check_func, message) in extreme_checks.items():
                if check_func(value):
                    errors.append(message)
            
            return len(errors) == 0, errors
            
        except Exception as e:
            logger.error(f"Error validating prediction input: {e}")
            return False, [f"Validation error: {str(e)}"]

# Global prediction service instance
prediction_service = PredictionService()

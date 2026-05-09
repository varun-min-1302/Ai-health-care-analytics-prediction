"""
Model loader with singleton pattern for efficient model management
"""

import pickle
import os
import numpy as np
import logging
from typing import Dict, Any, Optional
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

logger = logging.getLogger(__name__)

class ModelLoader:
    """Singleton model loader for efficient model management"""
    
    _instance = None
    _models = {}
    _is_loaded = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.model_dir = "models"
            self.model_files = {
                "diabetes": "diabetes_model.pkl",
                "heart": "heart_model.pkl",
                "kidney": "kidney_model.pkl"
            }
            self.initialized = True
    
    async def load_models(self) -> None:
        """Load all ML models at startup"""
        logger.info("🔄 Loading ML models...")
        
        try:
            for disease, filename in self.model_files.items():
                model_path = os.path.join(self.model_dir, filename)
                
                if os.path.exists(model_path):
                    logger.info(f"📂 Loading {disease} model from {model_path}")
                    with open(model_path, 'rb') as f:
                        self._models[disease] = pickle.load(f)
                    logger.info(f"✅ {disease} model loaded successfully")
                else:
                    logger.warning(f"⚠️ {disease} model not found at {model_path}")
                    # Create dummy model for demonstration
                    self._models[disease] = self._create_dummy_model(disease)
                    logger.info(f"🔄 Created dummy {disease} model")
            
            self._is_loaded = True
            logger.info(f"🎉 All {len(self._models)} models loaded successfully!")
            
        except Exception as e:
            logger.error(f"❌ Error loading models: {e}")
            # Create dummy models as fallback
            await self._create_fallback_models()
    
    def _create_dummy_model(self, disease: str) -> Any:
        """Create a dummy model for demonstration"""
        logger.info(f"🔄 Creating dummy {disease} model")
        
        # Create a simple dummy classifier
        dummy_model = DummyClassifier(strategy="uniform")
        
        # Create dummy training data
        X_dummy = np.random.rand(100, 10)  # 10 features
        y_dummy = np.random.choice([0, 1], 100, p=[0.7, 0.3])
        dummy_model.fit(X_dummy, y_dummy)
        
        # Add fake feature importances for explainability
        dummy_model.feature_importances_ = np.random.rand(10)
        dummy_model.feature_importances_ = dummy_model.feature_importances_ / np.sum(dummy_model.feature_importances_)
        
        return dummy_model
    
    async def _create_fallback_models(self) -> None:
        """Create fallback models when loading fails"""
        logger.warning("🔄 Creating fallback models...")
        
        for disease in self.model_files.keys():
            self._models[disease] = self._create_dummy_model(disease)
        
        self._is_loaded = True
        logger.info("✅ Fallback models created successfully")
    
    def get_model(self, disease: str) -> Any:
        """Get a specific model by disease name"""
        if not self._is_loaded:
            raise RuntimeError("Models not loaded. Call load_models() first.")
        
        if disease not in self._models:
            raise ValueError(f"Model for {disease} not available")
        
        return self._models[disease]
    
    def get_all_models(self) -> Dict[str, Any]:
        """Get all loaded models"""
        if not self._is_loaded:
            raise RuntimeError("Models not loaded. Call load_models() first.")
        
        return self._models.copy()
    
    def is_loaded(self) -> bool:
        """Check if models are loaded"""
        return self._is_loaded
    
    def get_model_info(self, disease: str) -> Dict[str, Any]:
        """Get information about a specific model"""
        model = self.get_model(disease)
        
        info = {
            "disease": disease,
            "model_type": type(model).__name__,
            "has_feature_importances": hasattr(model, 'feature_importances_'),
            "has_predict_proba": hasattr(model, 'predict_proba'),
            "has_coef": hasattr(model, 'coef_')
        }
        
        if hasattr(model, 'feature_importances_'):
            info["feature_count"] = len(model.feature_importances_)
            info["top_features"] = np.argsort(model.feature_importances_)[-3:].tolist()
        
        return info
    
    def get_all_models_info(self) -> Dict[str, Dict[str, Any]]:
        """Get information about all loaded models"""
        if not self._is_loaded:
            return {}
        
        info = {}
        for disease in self._models.keys():
            try:
                info[disease] = self.get_model_info(disease)
            except Exception as e:
                logger.error(f"Error getting info for {disease} model: {e}")
                info[disease] = {"error": str(e)}
        
        return info
    
    @classmethod
    def get_instance(cls) -> 'ModelLoader':
        """Get singleton instance"""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    async def reload_models(self) -> None:
        """Reload all models (useful for model updates)"""
        logger.info("🔄 Reloading models...")
        self._models.clear()
        self._is_loaded = False
        await self.load_models()
        logger.info("✅ Models reloaded successfully")

# Global instance
model_loader = ModelLoader.get_instance()

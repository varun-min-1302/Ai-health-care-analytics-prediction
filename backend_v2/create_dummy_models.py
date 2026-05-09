"""
Script to create dummy ML models for demonstration purposes
Run this script to generate placeholder models for testing
"""

import pickle
import numpy as np
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

def create_dummy_models():
    """Create dummy models for demonstration"""
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    print("🔄 Creating dummy ML models for demonstration...")
    
    # Diabetes model (RandomForest)
    print("📊 Creating diabetes model...")
    diabetes_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    
    # Create dummy training data for diabetes
    X_diabetes = np.random.rand(100, 13)  # 13 features for diabetes
    y_diabetes = np.random.choice([0, 1], 100, p=[0.7, 0.3])
    diabetes_model.fit(X_diabetes, y_diabetes)
    
    # Set feature names for explainability
    diabetes_model.feature_names = [
        'age', 'bmi', 'glucose', 'hba1c', 'systolic_bp', 'diastolic_bp', 
        'cholesterol', 'smoking_status', 'physical_activity', 'glucose_hba1c_ratio', 
        'avg_bp', 'bmi_indicator', 'age_indicator'
    ]
    
    # Heart disease model (Logistic Regression)
    print("❤️ Creating heart disease model...")
    heart_model = LogisticRegression(
        random_state=42,
        max_iter=1000
    )
    
    # Create dummy training data for heart disease
    X_heart = np.random.rand(100, 14)  # 14 features for heart
    y_heart = np.random.choice([0, 1], 100, p=[0.6, 0.4])
    heart_model.fit(X_heart, y_heart)
    
    # Set feature names for explainability
    heart_model.feature_names = [
        'age', 'gender', 'bmi', 'systolic_bp', 'diastolic_bp', 'cholesterol', 
        'heart_rate', 'smoking_status', 'physical_activity', 'pulse_pressure', 
        'mean_arterial_pressure', 'age_bmi_interaction', 'hypertension_indicator', 
        'cholesterol_age_ratio'
    ]
    
    # Kidney disease model (RandomForest)
    print("🫘 Creating kidney disease model...")
    kidney_model = RandomForestClassifier(
        n_estimators=50,
        max_depth=8,
        random_state=42
    )
    
    # Create dummy training data for kidney disease
    X_kidney = np.random.rand(100, 13)  # 13 features for kidney
    y_kidney = np.random.choice([0, 1], 100, p=[0.8, 0.2])
    kidney_model.fit(X_kidney, y_kidney)
    
    # Set feature names for explainability
    kidney_model.feature_names = [
        'age', 'bmi', 'glucose', 'creatinine', 'systolic_bp', 'diastolic_bp', 
        'heart_rate', 'physical_activity', 'estimated_gfr', 'glucose_creatinine_ratio', 
        'bp_category', 'age_category', 'bmi_impact'
    ]
    
    # Save models
    print("💾 Saving models...")
    
    with open('models/diabetes_model.pkl', 'wb') as f:
        pickle.dump(diabetes_model, f)
    
    with open('models/heart_model.pkl', 'wb') as f:
        pickle.dump(heart_model, f)
    
    with open('models/kidney_model.pkl', 'wb') as f:
        pickle.dump(kidney_model, f)
    
    print("✅ Dummy models created successfully!")
    print("📁 Models saved in 'models/' directory:")
    print("   - diabetes_model.pkl (RandomForest, 13 features)")
    print("   - heart_model.pkl (LogisticRegression, 14 features)")
    print("   - kidney_model.pkl (RandomForest, 13 features)")
    print("\n🚀 You can now run the FastAPI server with: python main.py")
    
    # Display model information
    print("\n📊 Model Information:")
    print(f"   Diabetes model: {type(diabetes_model).__name__}")
    print(f"   Heart model: {type(heart_model).__name__}")
    print(f"   Kidney model: {type(kidney_model).__name__}")
    
    print(f"\n🎯 Feature counts:")
    print(f"   Diabetes: {len(diabetes_model.feature_names)} features")
    print(f"   Heart: {len(heart_model.feature_names)} features")
    print(f"   Kidney: {len(kidney_model.feature_names)} features")

if __name__ == "__main__":
    create_dummy_models()

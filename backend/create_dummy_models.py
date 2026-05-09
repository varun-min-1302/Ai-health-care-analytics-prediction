"""
Script to create dummy ML models for demonstration purposes
Run this script to generate placeholder models for testing
"""

import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import os

def create_dummy_models():
    """Create dummy models for demonstration"""
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Diabetes model (RandomForest)
    diabetes_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    
    # Create dummy training data for diabetes
    X_diabetes = np.random.rand(100, 9)  # 9 features
    y_diabetes = np.random.choice([0, 1], 100, p=[0.7, 0.3])
    diabetes_model.fit(X_diabetes, y_diabetes)
    
    # Heart disease model (Logistic Regression)
    heart_model = LogisticRegression(
        random_state=42,
        max_iter=1000
    )
    
    # Create dummy training data for heart disease
    X_heart = np.random.rand(100, 12)  # 12 features
    y_heart = np.random.choice([0, 1], 100, p=[0.6, 0.4])
    heart_model.fit(X_heart, y_heart)
    
    # Kidney disease model (RandomForest)
    kidney_model = RandomForestClassifier(
        n_estimators=50,
        max_depth=8,
        random_state=42
    )
    
    # Create dummy training data for kidney disease
    X_kidney = np.random.rand(100, 11)  # 11 features
    y_kidney = np.random.choice([0, 1], 100, p=[0.8, 0.2])
    kidney_model.fit(X_kidney, y_kidney)
    
    # Save models
    with open('models/diabetes_model.pkl', 'wb') as f:
        pickle.dump(diabetes_model, f)
    
    with open('models/heart_model.pkl', 'wb') as f:
        pickle.dump(heart_model, f)
    
    with open('models/kidney_model.pkl', 'wb') as f:
        pickle.dump(kidney_model, f)
    
    print("✅ Dummy models created successfully!")
    print("📁 Models saved in 'models/' directory:")
    print("   - diabetes_model.pkl")
    print("   - heart_model.pkl") 
    print("   - kidney_model.pkl")
    print("\n🚀 You can now run the FastAPI server with: python main.py")

if __name__ == "__main__":
    create_dummy_models()

"""
Complete integration test for the healthcare AI application
Tests the full flow: Create Patient -> Predict -> Save Assessment -> Get Analytics
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000/api/v1"

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_health_check():
    """Test if the API is running"""
    print_section("1. Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ API is healthy")
            print(json.dumps(response.json(), indent=2))
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to API: {e}")
        print("Make sure the backend is running: python main.py")
        return False

def test_create_patient():
    """Test creating a new patient"""
    print_section("2. Create Patient")
    
    patient_data = {
        "name": "John Doe",
        "age": 45,
        "gender": "male",
        "smoking_status": "former",
        "alcohol_consumption": "moderate",
        "physical_activity": "moderate",
        "medical_conditions": ["hypertension"],
        "family_history": ["diabetes", "heart_disease"]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/patients", json=patient_data)
        if response.status_code == 200:
            result = response.json()
            patient_id = result['patient_id']
            print(f"✅ Patient created successfully")
            print(f"   Patient ID: {patient_id}")
            print(f"   Name: {result['name']}")
            print(f"   Age: {result['age']}")
            return patient_id
        else:
            print(f"❌ Failed to create patient: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error creating patient: {e}")
        return None

def test_prediction():
    """Test risk prediction"""
    print_section("3. Get Risk Prediction")
    
    prediction_data = {
        "age": 45,
        "gender": "male",
        "systolic_bp": 140.0,
        "diastolic_bp": 90.0,
        "heart_rate": 75.0,
        "bmi": 28.5,
        "glucose": 150.0,
        "hba1c": 6.8,
        "cholesterol": 220.0,
        "creatinine": 1.2,
        "smoking_status": "former",
        "physical_activity": "moderate"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/predict", json=prediction_data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Prediction successful")
            print(f"\n   Overall Risk Score: {result['overall_risk_score']}/100")
            print(f"\n   Diabetes Risk:")
            print(f"      Level: {result['diabetes']['risk_level']}")
            print(f"      Probability: {result['diabetes']['probability']:.2%}")
            print(f"\n   Heart Disease Risk:")
            print(f"      Level: {result['heart']['risk_level']}")
            print(f"      Probability: {result['heart']['probability']:.2%}")
            print(f"\n   Kidney Disease Risk:")
            print(f"      Level: {result['kidney']['risk_level']}")
            print(f"      Probability: {result['kidney']['probability']:.2%}")
            print(f"\n   Recommendations:")
            for i, rec in enumerate(result['recommendations'], 1):
                print(f"      {i}. {rec}")
            return result
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error getting prediction: {e}")
        return None

def test_save_assessment(patient_id, prediction):
    """Test saving assessment to database"""
    print_section("4. Save Assessment")
    
    assessment_data = {
        "patient_id": patient_id,
        "systolic_bp": 140.0,
        "diastolic_bp": 90.0,
        "heart_rate": 75.0,
        "temperature": 98.6,
        "respiratory_rate": 16.0,
        "height": 175.0,
        "weight": 85.0,
        "bmi": 28.5,
        "glucose": 150.0,
        "hba1c": 6.8,
        "cholesterol": 220.0,
        "creatinine": 1.2,
        "diabetes_probability": prediction['diabetes']['probability'],
        "diabetes_risk_level": prediction['diabetes']['risk_level'],
        "heart_probability": prediction['heart']['probability'],
        "heart_risk_level": prediction['heart']['risk_level'],
        "kidney_probability": prediction['kidney']['probability'],
        "kidney_risk_level": prediction['kidney']['risk_level'],
        "overall_risk_score": prediction['overall_risk_score'],
        "recommendations": prediction['recommendations']
    }
    
    try:
        response = requests.post(f"{BASE_URL}/assessments", json=assessment_data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Assessment saved successfully")
            print(f"   Assessment ID: {result['assessment_id']}")
            print(f"   Patient ID: {result['patient_id']}")
            return result['assessment_id']
        else:
            print(f"❌ Failed to save assessment: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"❌ Error saving assessment: {e}")
        return None

def test_get_analytics():
    """Test getting dashboard analytics"""
    print_section("5. Get Dashboard Analytics")
    
    try:
        response = requests.get(f"{BASE_URL}/analytics")
        if response.status_code == 200:
            result = response.json()
            data = result['data']
            print("✅ Analytics retrieved successfully")
            print(f"\n   Total Patients: {data['total_patients']}")
            print(f"   Total Assessments: {data['total_assessments']}")
            print(f"   Average Risk Score: {data['average_risk_score']}")
            print(f"\n   Risk Distribution:")
            for level, count in data['risk_distribution'].items():
                print(f"      {level}: {count}")
            print(f"\n   Recent Assessments: {len(data['recent_assessments'])}")
            return True
        else:
            print(f"❌ Failed to get analytics: {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print(f"❌ Error getting analytics: {e}")
        return False

def test_get_patient(patient_id):
    """Test retrieving patient details"""
    print_section("6. Get Patient Details")
    
    try:
        response = requests.get(f"{BASE_URL}/patients/{patient_id}")
        if response.status_code == 200:
            patient = response.json()
            print("✅ Patient retrieved successfully")
            print(f"   ID: {patient['id']}")
            print(f"   Name: {patient['name']}")
            print(f"   Age: {patient['age']}")
            print(f"   Gender: {patient['gender']}")
            return True
        else:
            print(f"❌ Failed to get patient: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting patient: {e}")
        return False

def run_complete_test():
    """Run the complete integration test"""
    print("\n" + "🏥 "*20)
    print("   HEALTHCARE AI - COMPLETE INTEGRATION TEST")
    print("🏥 "*20)
    
    # Test 1: Health Check
    if not test_health_check():
        print("\n❌ Cannot proceed without a healthy API")
        return False
    
    # Test 2: Create Patient
    patient_id = test_create_patient()
    if not patient_id:
        print("\n❌ Cannot proceed without creating a patient")
        return False
    
    # Test 3: Get Prediction
    prediction = test_prediction()
    if not prediction:
        print("\n❌ Cannot proceed without prediction")
        return False
    
    # Test 4: Save Assessment
    assessment_id = test_save_assessment(patient_id, prediction)
    if not assessment_id:
        print("\n❌ Failed to save assessment")
        return False
    
    # Test 5: Get Analytics
    if not test_get_analytics():
        print("\n❌ Failed to get analytics")
        return False
    
    # Test 6: Get Patient
    if not test_get_patient(patient_id):
        print("\n❌ Failed to retrieve patient")
        return False
    
    # Success!
    print_section("✅ ALL TESTS PASSED!")
    print("\n🎉 Complete integration test successful!")
    print(f"\nCreated:")
    print(f"  - Patient ID: {patient_id}")
    print(f"  - Assessment ID: {assessment_id}")
    print(f"\nThe application is fully functional!")
    print("\nNext steps:")
    print("  1. Open http://localhost:3000 in your browser")
    print("  2. Navigate to /assessment")
    print("  3. Fill in the form and submit")
    print("  4. Check /dashboard to see the results")
    
    return True

if __name__ == "__main__":
    try:
        success = run_complete_test()
        exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        exit(1)

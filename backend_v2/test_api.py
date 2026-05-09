"""
Test script for AI Healthcare Analytics API v2.0
Run this to test all endpoints with sample data
"""

import requests
import json
import time
from typing import Dict, Any

# Base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test health check endpoint"""
    print("🔍 Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_prediction():
    """Test disease prediction endpoint"""
    print("\n🧠 Testing disease prediction...")
    
    # Sample patient data
    patient_data = {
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
        response = requests.post(
            f"{BASE_URL}/api/v1/predict",
            json=patient_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_dashboard():
    """Test dashboard analytics endpoint"""
    print("\n📊 Testing dashboard analytics...")
    try:
        response = requests.get(f"{BASE_URL}/api/v1/dashboard")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_report_generation():
    """Test report generation endpoint"""
    print("\n📄 Testing report generation...")
    
    report_data = {
        "patient_id": None,  # Generate sample report
        "include_recommendations": True,
        "include_explainability": True
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/v1/generate-report",
            json=report_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_model_info():
    """Test model info endpoint"""
    print("\n🤖 Testing model info...")
    try:
        response = requests.get(f"{BASE_URL}/api/v1/models/info")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_invalid_input():
    """Test input validation"""
    print("\n❌ Testing invalid input validation...")
    
    invalid_data = {
        "age": -5,  # Invalid age
        "gender": "invalid",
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
        response = requests.post(
            f"{BASE_URL}/api/v1/predict",
            json=invalid_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        # Should return 422 for validation error
        return response.status_code == 422
    except Exception as e:
        print(f"Error: {e}")
        return False

def performance_test():
    """Test API performance"""
    print("\n⚡ Performance test (10 consecutive requests)...")
    
    patient_data = {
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
    
    times = []
    success_count = 0
    
    for i in range(10):
        start_time = time.time()
        try:
            response = requests.post(
                f"{BASE_URL}/api/v1/predict",
                json=patient_data,
                headers={"Content-Type": "application/json"}
            )
            end_time = time.time()
            
            if response.status_code == 200:
                success_count += 1
                times.append(end_time - start_time)
                print(f"Request {i+1}: {(end_time - start_time)*1000:.2f}ms ✅")
            else:
                print(f"Request {i+1}: Failed with status {response.status_code} ❌")
                
        except Exception as e:
            print(f"Request {i+1}: Error - {e} ❌")
    
    if times:
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print(f"\n📈 Performance Results:")
        print(f"Success Rate: {success_count}/10 ({success_count*10}%)")
        print(f"Average Response Time: {avg_time*1000:.2f}ms")
        print(f"Min Response Time: {min_time*1000:.2f}ms")
        print(f"Max Response Time: {max_time*1000:.2f}ms")
        
        if avg_time < 1.0:
            print("🚀 Performance: Excellent (<1s)")
        elif avg_time < 2.0:
            print("✅ Performance: Good (<2s)")
        else:
            print("⚠️ Performance: Needs improvement (>2s)")

def test_comprehensive_scenario():
    """Test comprehensive scenario with multiple patients"""
    print("\n🧪 Testing comprehensive scenario...")
    
    # Test different patient profiles
    patient_profiles = [
        {
            "name": "Low Risk Patient",
            "data": {
                "age": 25,
                "gender": "female",
                "systolic_bp": 110.0,
                "diastolic_bp": 70.0,
                "heart_rate": 65.0,
                "bmi": 22.0,
                "glucose": 85.0,
                "hba1c": 5.2,
                "cholesterol": 170.0,
                "creatinine": 0.8,
                "smoking_status": "never",
                "physical_activity": "high"
            }
        },
        {
            "name": "Medium Risk Patient",
            "data": {
                "age": 55,
                "gender": "male",
                "systolic_bp": 135.0,
                "diastolic_bp": 85.0,
                "heart_rate": 80.0,
                "bmi": 27.0,
                "glucose": 120.0,
                "hba1c": 6.0,
                "cholesterol": 210.0,
                "creatinine": 1.1,
                "smoking_status": "former",
                "physical_activity": "moderate"
            }
        },
        {
            "name": "High Risk Patient",
            "data": {
                "age": 65,
                "gender": "male",
                "systolic_bp": 160.0,
                "diastolic_bp": 100.0,
                "heart_rate": 90.0,
                "bmi": 32.0,
                "glucose": 180.0,
                "hba1c": 7.5,
                "cholesterol": 280.0,
                "creatinine": 1.8,
                "smoking_status": "current",
                "physical_activity": "low"
            }
        }
    ]
    
    results = []
    
    for profile in patient_profiles:
        print(f"\n📋 Testing {profile['name']}...")
        try:
            response = requests.post(
                f"{BASE_URL}/api/v1/predict",
                json=profile["data"],
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                results.append({
                    "name": profile["name"],
                    "overall_risk_score": result.get("overall_risk_score", 0),
                    "diabetes_risk": result.get("diabetes", {}).get("risk_level", "Unknown"),
                    "heart_risk": result.get("heart", {}).get("risk_level", "Unknown"),
                    "kidney_risk": result.get("kidney", {}).get("risk_level", "Unknown"),
                    "recommendations_count": len(result.get("recommendations", []))
                })
                print(f"✅ Overall Risk Score: {result.get('overall_risk_score', 0)}")
                print(f"📊 Risk Levels: Diabetes={result.get('diabetes', {}).get('risk_level')}, Heart={result.get('heart', {}).get('risk_level')}, Kidney={result.get('kidney', {}).get('risk_level')}")
            else:
                print(f"❌ Failed with status {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error - {e}")
    
    if results:
        print(f"\n📈 Comprehensive Test Results:")
        for result in results:
            print(f"   {result['name']}: Score={result['overall_risk_score']}, Recommendations={result['recommendations_count']}")
    
    return len(results) == len(patient_profiles)

def main():
    """Run all tests"""
    print("🧪 AI Healthcare Analytics API v2.0 - Test Suite")
    print("=" * 60)
    
    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code != 200:
            print("❌ Server is not responding. Please start the server first:")
            print("   python main.py")
            return
    except:
        print("❌ Cannot connect to server. Please start the server first:")
        print("   python main.py")
        return
    
    print("✅ Server is running. Starting tests...\n")
    
    # Run all tests
    tests = [
        ("Health Check", test_health_check),
        ("Model Info", test_model_info),
        ("Disease Prediction", test_prediction),
        ("Dashboard Analytics", test_dashboard),
        ("Report Generation", test_report_generation),
        ("Input Validation", test_invalid_input),
        ("Comprehensive Scenario", test_comprehensive_scenario),
        ("Performance Test", performance_test)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results Summary:")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:.<30} {status}")
        if result:
            passed += 1
    
    print(f"\nTotal: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! API is working correctly.")
    else:
        print("⚠️ Some tests failed. Check the logs above for details.")
    
    print(f"\n🌐 API Documentation: {BASE_URL}/docs")
    print(f"📊 Interactive UI: {BASE_URL}/redoc")

if __name__ == "__main__":
    main()

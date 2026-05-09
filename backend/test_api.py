"""
Test script for AI Healthcare Analytics API
Run this to test all endpoints with sample data
"""

import requests
import json
import time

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
        "systolic_bp": 140,
        "diastolic_bp": 90,
        "heart_rate": 75,
        "bmi": 28.5,
        "glucose": 150,
        "hba1c": 6.8,
        "cholesterol": 220,
        "creatinine": 1.2,
        "smoking_status": "former"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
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
        response = requests.get(f"{BASE_URL}/dashboard")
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
        "format": "json"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate-report",
            json=report_data,
            headers={"Content-Type": "application/json"}
        )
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
        "systolic_bp": 140,
        "diastolic_bp": 90,
        "heart_rate": 75,
        "bmi": 28.5,
        "glucose": 150,
        "hba1c": 6.8,
        "cholesterol": 220,
        "creatinine": 1.2,
        "smoking_status": "former"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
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
        "systolic_bp": 140,
        "diastolic_bp": 90,
        "heart_rate": 75,
        "bmi": 28.5,
        "glucose": 150,
        "hba1c": 6.8,
        "cholesterol": 220,
        "creatinine": 1.2,
        "smoking_status": "former"
    }
    
    times = []
    success_count = 0
    
    for i in range(10):
        start_time = time.time()
        try:
            response = requests.post(
                f"{BASE_URL}/predict",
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
        
        if avg_time < 2.0:
            print("🚀 Performance: Excellent (<2s)")
        elif avg_time < 5.0:
            print("✅ Performance: Good (<5s)")
        else:
            print("⚠️ Performance: Needs improvement (>5s)")

def main():
    """Run all tests"""
    print("🧪 AI Healthcare Analytics API - Test Suite")
    print("=" * 50)
    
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
        ("Disease Prediction", test_prediction),
        ("Dashboard Analytics", test_dashboard),
        ("Report Generation", test_report_generation),
        ("Input Validation", test_invalid_input),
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
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    print("=" * 50)
    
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

if __name__ == "__main__":
    main()

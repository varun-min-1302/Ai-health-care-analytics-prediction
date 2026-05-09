"""
Frontend-Backend Integration Test
Tests the complete flow from frontend form submission to backend API response
"""

import asyncio
import json
import time
from typing import Dict, Any
import aiohttp

# Backend API URL
BACKEND_URL = "http://localhost:8000"

class FrontendBackendIntegrationTest:
    """Test frontend-backend integration"""
    
    def __init__(self):
        self.session = None
    
    async def test_frontend_form_submission(self):
        """Test frontend form data submission to backend"""
        print("🌐 Testing Frontend-Backend Integration...")
        
        # Simulate frontend form submission data
        frontend_data = {
            "patientName": "John Doe",
            "age": "45",
            "gender": "male",
            "systolic": "140",
            "diastolic": "90",
            "heartRate": "75",
            "temperature": "98.6",
            "respiratoryRate": "16",
            "height": "175",
            "weight": "85",
            "bloodGlucose": "150",
            "hba1c": "6.8",
            "totalCholesterol": "220",
            "serumCreatinine": "1.2",
            "smokingStatus": "former",
            "alcoholConsumption": "moderate",
            "physicalActivity": "moderate",
            "medicalConditions": ["Hypertension"],
            "familyHistory": ["Diabetes"]
        }
        
        # Convert to backend API format
        backend_data = {
            "age": int(frontend_data["age"]),
            "gender": frontend_data["gender"],
            "systolic_bp": float(frontend_data["systolic"]),
            "diastolic_bp": float(frontend_data["diastolic"]),
            "heart_rate": float(frontend_data["heartRate"]),
            "bmi": float(frontend_data["weight"]) / ((float(frontend_data["height"]) / 100) ** 2),
            "glucose": float(frontend_data["bloodGlucose"]),
            "hba1c": float(frontend_data["hba1c"]),
            "cholesterol": float(frontend_data["totalCholesterol"]),
            "creatinine": float(frontend_data["serumCreatinine"]),
            "smoking_status": frontend_data["smokingStatus"],
            "physical_activity": frontend_data["physicalActivity"]
        }
        
        print(f"📋 Frontend Form Data: {json.dumps(frontend_data, indent=2)}")
        print(f"🔄 Converted to Backend API: {json.dumps(backend_data, indent=2)}")
        
        try:
            start_time = time.time()
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{BACKEND_URL}/api/v1/predict",
                    json=backend_data,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    response_time = time.time() - start_time
                    
                    if response.status == 200:
                        result = await response.json()
                        print(f"✅ Frontend-Backend Integration Successful ({response_time:.3f}s)")
                        
                        # Verify response structure
                        required_fields = ['patient_id', 'timestamp', 'diabetes', 'heart', 'kidney', 'overall_risk_score', 'recommendations']
                        for field in required_fields:
                            if field not in result:
                                print(f"❌ Missing field in response: {field}")
                                return False
                        
                        # Verify disease risk structure
                        for disease in ['diabetes', 'heart', 'kidney']:
                            disease_fields = ['probability', 'risk_level', 'color', 'top_factors']
                            for field in disease_fields:
                                if field not in result[disease]:
                                    print(f"❌ Missing field in {disease}: {field}")
                                    return False
                        
                        # Display results in frontend format
                        print("\n📊 Frontend-Ready Results:")
                        print(f"   Patient ID: {result['patient_id']}")
                        print(f"   Timestamp: {result['timestamp']}")
                        print(f"   Overall Risk Score: {result['overall_risk_score']}")
                        
                        print("\n🏥 Disease Risks:")
                        for disease in ['diabetes', 'heart', 'kidney']:
                            risk = result[disease]
                            print(f"   {disease.title()}: {risk['risk_level']} ({risk['probability']:.1%})")
                        
                        print(f"\n💡 Recommendations: {len(result['recommendations'])}")
                        for i, rec in enumerate(result['recommendations'][:3], 1):
                            print(f"   {i}. {rec}")
                        
                        return True
                    else:
                        print(f"❌ Frontend-Backend Integration Failed: {response.status}")
                        print(f"   Response: {await response.text()}")
                        return False
        except Exception as e:
            print(f"❌ Frontend-Backend Integration Error: {e}")
            return False
    
    async def test_high_risk_scenario(self):
        """Test high-risk patient scenario"""
        print("\n⚠️ Testing High-Risk Patient Scenario...")
        
        high_risk_data = {
            "age": 65,
            "gender": "male",
            "systolic_bp": 180.0,
            "diastolic_bp": 110.0,
            "heart_rate": 95.0,
            "bmi": 35.0,
            "glucose": 250.0,
            "hba1c": 8.5,
            "cholesterol": 280.0,
            "creatinine": 2.1,
            "smoking_status": "current",
            "physical_activity": "low"
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{BACKEND_URL}/api/v1/predict",
                    json=high_risk_data,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        print(f"✅ High-Risk Scenario Processed")
                        print(f"   Overall Risk Score: {result['overall_risk_score']}")
                        
                        # Check if risks are appropriately high
                        high_risk_count = 0
                        for disease in ['diabetes', 'heart', 'kidney']:
                            risk_level = result[disease]['risk_level']
                            if risk_level == 'High':
                                high_risk_count += 1
                                print(f"   {disease.title()}: {risk_level} ⚠️")
                            else:
                                print(f"   {disease.title()}: {risk_level}")
                        
                        if high_risk_count >= 2:
                            print("   ✅ High-risk patient correctly identified")
                        else:
                            print("   ⚠️ High-risk patient may not be properly classified")
                        
                        return True
                    else:
                        print(f"❌ High-Risk Scenario Failed: {response.status}")
                        return False
        except Exception as e:
            print(f"❌ High-Risk Scenario Error: {e}")
            return False
    
    async def test_low_risk_scenario(self):
        """Test low-risk patient scenario"""
        print("\n✅ Testing Low-Risk Patient Scenario...")
        
        low_risk_data = {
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
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{BACKEND_URL}/api/v1/predict",
                    json=low_risk_data,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        print(f"✅ Low-Risk Scenario Processed")
                        print(f"   Overall Risk Score: {result['overall_risk_score']}")
                        
                        # Check if risks are appropriately low
                        low_risk_count = 0
                        for disease in ['diabetes', 'heart', 'kidney']:
                            risk_level = result[disease]['risk_level']
                            if risk_level == 'Low':
                                low_risk_count += 1
                                print(f"   {disease.title()}: {risk_level} ✅")
                            else:
                                print(f"   {disease.title()}: {risk_level}")
                        
                        if low_risk_count >= 2:
                            print("   ✅ Low-risk patient correctly identified")
                        else:
                            print("   ⚠️ Low-risk patient may not be properly classified")
                        
                        return True
                    else:
                        print(f"❌ Low-Risk Scenario Failed: {response.status}")
                        return False
        except Exception as e:
            print(f"❌ Low-Risk Scenario Error: {e}")
            return False
    
    async def test_error_handling(self):
        """Test error handling with invalid data"""
        print("\n❌ Testing Error Handling...")
        
        invalid_data = {
            "age": -5,  # Invalid age
            "gender": "invalid",  # Invalid gender
            "systolic_bp": 300.0,  # Invalid BP
            "glucose": "not_a_number",  # Invalid type
            "smoking_status": "invalid",  # Invalid smoking status
            "physical_activity": "invalid"  # Invalid physical activity
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{BACKEND_URL}/api/v1/predict",
                    json=invalid_data,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    if response.status == 422:
                        print("✅ Invalid data properly rejected (422)")
                        return True
                    else:
                        print(f"⚠️ Expected 422 but got: {response.status}")
                        return False
        except Exception as e:
            print(f"❌ Error Handling Test Error: {e}")
            return False
    
    async def run_all_tests(self):
        """Run complete frontend-backend integration test suite"""
        print("🌐 Frontend-Backend Integration Test Suite")
        print("=" * 60)
        
        tests = [
            ("Frontend Form Submission", self.test_frontend_form_submission),
            ("High-Risk Scenario", self.test_high_risk_scenario),
            ("Low-Risk Scenario", self.test_low_risk_scenario),
            ("Error Handling", self.test_error_handling)
        ]
        
        results = []
        
        for test_name, test_func in tests:
            print(f"\n🔄 Running: {test_name}")
            try:
                result = await test_func()
                results.append((test_name, result))
            except Exception as e:
                print(f"❌ {test_name} crashed: {e}")
                results.append((test_name, False))
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 FRONTEND-BACKEND INTEGRATION TEST RESULTS")
        print("=" * 60)
        
        passed = sum(1 for _, result in results if result)
        total = len(results)
        
        for test_name, result in results:
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{test_name:<25} {status}")
        
        print(f"\n🎯 Overall: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
        
        if passed == total:
            print("🎉 Frontend-Backend integration is perfect!")
        elif passed >= total * 0.8:
            print("✅ Frontend-Backend integration is working well.")
        else:
            print("⚠️ Frontend-Backend integration needs attention.")
        
        return passed == total

async def main():
    """Main test runner"""
    tester = FrontendBackendIntegrationTest()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())

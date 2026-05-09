"""
Integration Test Suite - Frontend + Backend Testing
Tests the complete end-to-end flow between frontend and backend
"""

import asyncio
import json
import time
from typing import Dict, Any
import aiohttp

# Backend API URL
BACKEND_URL = "http://localhost:8000"

class IntegrationTester:
    """Test integration between frontend and backend"""
    
    def __init__(self):
        self.session = None
    
    async def test_health_check(self):
        """Test backend health check"""
        print("🔍 Testing backend health check...")
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{BACKEND_URL}/health") as response:
                    if response.status == 200:
                        data = await response.json()
                        print(f"✅ Health check passed: {data}")
                        return True
                    else:
                        print(f"❌ Health check failed: {response.status}")
                        return False
        except Exception as e:
            print(f"❌ Health check error: {e}")
            return False
    
    async def test_prediction_endpoint(self):
        """Test prediction endpoint with valid data"""
        print("\n🧠 Testing prediction endpoint...")
        
        test_data = {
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
            start_time = time.time()
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{BACKEND_URL}/api/v1/predict",
                    json=test_data,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    response_time = time.time() - start_time
                    
                    if response.status == 200:
                        result = await response.json()
                        print(f"✅ Prediction successful ({response_time:.2f}s)")
                        print(f"   Overall Risk Score: {result.get('overall_risk_score', 'N/A')}")
                        print(f"   Diabetes Risk: {result.get('diabetes', {}).get('risk_level', 'N/A')} ({result.get('diabetes', {}).get('probability', 0):.2%})")
                        print(f"   Heart Risk: {result.get('heart', {}).get('risk_level', 'N/A')} ({result.get('heart', {}).get('probability', 0):.2%})")
                        print(f"   Kidney Risk: {result.get('kidney', {}).get('risk_level', 'N/A')} ({result.get('kidney', {}).get('probability', 0):.2%})")
                        print(f"   Recommendations: {len(result.get('recommendations', []))} provided")
                        
                        # Validate response structure
                        required_fields = ['diabetes', 'heart', 'kidney', 'overall_risk_score', 'recommendations']
                        for field in required_fields:
                            if field not in result:
                                print(f"⚠️ Missing field: {field}")
                        
                        return True
                    else:
                        print(f"❌ Prediction failed: {response.status}")
                        print(f"   Response: {await response.text()}")
                        return False
        except Exception as e:
            print(f"❌ Prediction error: {e}")
            return False
    
    async def test_invalid_data(self):
        """Test prediction endpoint with invalid data"""
        print("\n❌ Testing invalid data handling...")
        
        invalid_data = {
            "age": -5,  # Invalid age
            "gender": "invalid",  # Invalid gender
            "systolic_bp": 300.0,  # Invalid BP
            "glucose": "not_a_number",  # Invalid type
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
            print(f"❌ Invalid data test error: {e}")
            return False
    
    async def test_dashboard_endpoint(self):
        """Test dashboard analytics endpoint"""
        print("\n📊 Testing dashboard endpoint...")
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{BACKEND_URL}/api/v1/dashboard") as response:
                    if response.status == 200:
                        data = await response.json()
                        print("✅ Dashboard data retrieved:")
                        print(f"   Total Patients: {data.get('total_patients', 'N/A')}")
                        print(f"   High Risk Patients: {data.get('high_risk_patients', 'N/A')}")
                        print(f"   Average Risk Score: {data.get('average_risk_score', 'N/A')}")
                        return True
                    else:
                        print(f"❌ Dashboard failed: {response.status}")
                        return False
        except Exception as e:
            print(f"❌ Dashboard error: {e}")
            return False
    
    async def test_report_endpoint(self):
        """Test report generation endpoint"""
        print("\n📄 Testing report generation...")
        
        report_data = {
            "patient_id": None,  # Generate sample report
            "include_recommendations": True,
            "include_explainability": True
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{BACKEND_URL}/api/v1/generate-report",
                    json=report_data,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        print("✅ Report generated successfully:")
                        print(f"   Report ID: {result.get('report_id', 'N/A')}")
                        print(f"   Patient Summary: {bool(result.get('patient_summary', {}))}")
                        print(f"   Risk Analysis: {bool(result.get('risk_analysis', {}))}")
                        print(f"   Recommendations: {len(result.get('recommendations', []))}")
                        return True
                    else:
                        print(f"❌ Report generation failed: {response.status}")
                        return False
        except Exception as e:
            print(f"❌ Report error: {e}")
            return False
    
    async def test_performance(self):
        """Test API performance with multiple requests"""
        print("\n⚡ Performance testing...")
        
        test_data = {
            "age": 35,
            "gender": "female",
            "systolic_bp": 120.0,
            "diastolic_bp": 80.0,
            "heart_rate": 70.0,
            "bmi": 24.0,
            "glucose": 95.0,
            "hba1c": 5.4,
            "cholesterol": 180.0,
            "creatinine": 0.9,
            "smoking_status": "never",
            "physical_activity": "high"
        }
        
        times = []
        success_count = 0
        
        for i in range(10):
            start_time = time.time()
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f"{BACKEND_URL}/api/v1/predict",
                        json=test_data,
                        headers={"Content-Type": "application/json"}
                    ) as response:
                        response_time = time.time() - start_time
                        times.append(response_time)
                        
                        if response.status == 200:
                            success_count += 1
                            print(f"   Request {i+1}: {response_time:.3f}s ✅")
                        else:
                            print(f"   Request {i+1}: {response.status} ❌")
            except Exception as e:
                print(f"   Request {i+1}: Error - {e}")
        
        if times:
            avg_time = sum(times) / len(times)
            min_time = min(times)
            max_time = max(times)
            
            print(f"\n📈 Performance Results:")
            print(f"   Success Rate: {success_count}/10 ({success_count*10}%)")
            print(f"   Average Time: {avg_time:.3f}s")
            print(f"   Min Time: {min_time:.3f}s")
            print(f"   Max Time: {max_time:.3f}s")
            
            # Performance criteria
            if avg_time < 1.0:
                print("   🚀 Performance: Excellent (<1s)")
            elif avg_time < 2.0:
                print("   ✅ Performance: Good (<2s)")
            else:
                print("   ⚠️ Performance: Needs improvement (>2s)")
        
        return success_count >= 8  # At least 80% success rate
    
    async def run_all_tests(self):
        """Run complete integration test suite"""
        print("🧪 AI Healthcare Analytics - Integration Test Suite")
        print("=" * 60)
        
        tests = [
            ("Health Check", self.test_health_check),
            ("Prediction API", self.test_prediction_endpoint),
            ("Invalid Data", self.test_invalid_data),
            ("Dashboard API", self.test_dashboard_endpoint),
            ("Report Generation", self.test_report_endpoint),
            ("Performance Test", self.test_performance)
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
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for _, result in results if result)
        total = len(results)
        
        for test_name, result in results:
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{test_name:<25} {status}")
        
        print(f"\n🎯 Overall: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
        
        if passed == total:
            print("🎉 All tests passed! System is ready for production.")
        elif passed >= total * 0.8:
            print("✅ Most tests passed. System is nearly ready.")
        else:
            print("⚠️ Some tests failed. Review issues before deployment.")
        
        return passed == total

async def main():
    """Main test runner"""
    tester = IntegrationTester()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())

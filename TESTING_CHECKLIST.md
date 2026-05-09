# Healthcare AI Web App - Testing Checklist

## ✅ Pre-Testing Setup

- [ ] Backend server is running on `http://localhost:8000`
- [ ] Frontend server is running on `http://localhost:3000`
- [ ] Database file `backend_v2/healthcare_ai.db` exists
- [ ] ML models exist in `backend_v2/models/` directory
- [ ] No console errors in browser developer tools
- [ ] No errors in backend terminal

---

## 🧪 Backend API Tests

### Health Check
- [ ] Visit `http://localhost:8000/health`
- [ ] Response shows `"status": "healthy"`
- [ ] Response shows `"models": "loaded"`

### API Documentation
- [ ] Visit `http://localhost:8000/docs`
- [ ] Swagger UI loads correctly
- [ ] All endpoints are visible:
  - POST /api/v1/patients
  - POST /api/v1/predict
  - POST /api/v1/assessments
  - GET /api/v1/analytics
  - GET /api/v1/patients/{id}
  - GET /api/v1/assessments

### Create Patient Endpoint
- [ ] Open Swagger UI at `/docs`
- [ ] Find POST /api/v1/patients
- [ ] Click "Try it out"
- [ ] Enter test data:
```json
{
  "name": "Test Patient",
  "age": 45,
  "gender": "male",
  "smoking_status": "never",
  "alcohol_consumption": "none",
  "physical_activity": "moderate",
  "medical_conditions": ["hypertension"],
  "family_history": ["diabetes"]
}
```
- [ ] Click "Execute"
- [ ] Response code is 200
- [ ] Response includes `patient_id` (should be an integer)
- [ ] Response includes patient name and age

### Prediction Endpoint
- [ ] Find POST /api/v1/predict in Swagger UI
- [ ] Click "Try it out"
- [ ] Enter test data:
```json
{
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
  "smoking_status": "former",
  "physical_activity": "moderate"
}
```
- [ ] Click "Execute"
- [ ] Response code is 200
- [ ] Response includes diabetes risk (probability, risk_level, color)
- [ ] Response includes heart risk
- [ ] Response includes kidney risk
- [ ] Response includes overall_risk_score (0-100)
- [ ] Response includes recommendations array

### Analytics Endpoint
- [ ] Find GET /api/v1/analytics in Swagger UI
- [ ] Click "Try it out" and "Execute"
- [ ] Response code is 200
- [ ] Response includes total_patients
- [ ] Response includes total_assessments
- [ ] Response includes average_risk_score
- [ ] Response includes risk_distribution object
- [ ] Response includes recent_assessments array

---

## 🎨 Frontend Tests

### Landing Page
- [ ] Visit `http://localhost:3000`
- [ ] Page loads without errors
- [ ] "Start Assessment" button is visible
- [ ] Clicking "Start Assessment" navigates to `/assessment`

### Assessment Form - Basic Functionality
- [ ] Visit `http://localhost:3000/assessment`
- [ ] Form loads correctly
- [ ] All sections are visible:
  - Patient Information
  - Vital Signs
  - Body Measurements
  - Lab Results
  - Lifestyle Factors
  - Medical Conditions
  - Family History

### Assessment Form - Input Fields
- [ ] Patient Name field accepts text input
- [ ] Age field accepts numbers only
- [ ] Gender dropdown has options: Male, Female, Other
- [ ] Systolic BP field accepts numbers
- [ ] Diastolic BP field accepts numbers
- [ ] Heart Rate field accepts numbers
- [ ] Temperature field has default value (98.6)
- [ ] Respiratory Rate field has default value (16)
- [ ] Height field accepts numbers
- [ ] Weight field accepts numbers
- [ ] Glucose field accepts numbers
- [ ] HbA1c field has default value (5.5)
- [ ] Cholesterol field accepts numbers
- [ ] Creatinine field has default value (1.0)

### Assessment Form - Checkboxes (CRITICAL)
- [ ] Medical Conditions section has checkboxes
- [ ] Can click "diabetes" checkbox - it becomes checked ✓
- [ ] Can click "diabetes" again - it becomes unchecked
- [ ] Can select multiple conditions simultaneously
- [ ] Checkbox state persists when clicking other fields
- [ ] Family History section has checkboxes
- [ ] Can click "heart_disease" checkbox - it becomes checked ✓
- [ ] Can click "heart_disease" again - it becomes unchecked
- [ ] Can select multiple family history items simultaneously
- [ ] All checkboxes are clickable and responsive

### Assessment Form - Dropdowns
- [ ] Smoking Status dropdown works
- [ ] Options: Never, Former, Current
- [ ] Alcohol Consumption dropdown works
- [ ] Options: None, Moderate, Heavy
- [ ] Physical Activity dropdown works
- [ ] Options: Low, Moderate, High

### Assessment Form - Validation
- [ ] Try submitting empty form
- [ ] Error message appears: "Please fill in all required fields"
- [ ] Fill only Patient Name
- [ ] Try submitting - validation error appears
- [ ] Fill all required fields (marked with *)
- [ ] Form should be submittable

### Assessment Form - Submission Flow
- [ ] Fill in complete form with valid data:
  - Patient Name: "John Doe"
  - Age: 45
  - Gender: Male
  - Systolic BP: 140
  - Diastolic BP: 90
  - Heart Rate: 75
  - Height: 175
  - Weight: 85
  - Glucose: 150
  - Cholesterol: 220
  - Select 1-2 medical conditions
  - Select 1-2 family history items
- [ ] Click "Analyze Risk" button
- [ ] Button shows loading spinner
- [ ] Button text changes to "Analyzing..."
- [ ] Toast notification appears: "Patient created with ID: X"
- [ ] Toast notification appears: "Risk analysis completed!"
- [ ] Toast notification appears: "Assessment saved to database!"
- [ ] Results card appears below form

### Assessment Form - Results Display
- [ ] Results card has green background
- [ ] Shows "Risk Analysis Complete" with checkmark
- [ ] Displays three risk cards:
  - Diabetes Risk (with color and percentage)
  - Heart Disease Risk (with color and percentage)
  - Kidney Disease Risk (with color and percentage)
- [ ] Shows Overall Risk Score (0-100)
- [ ] Shows Recommendations list
- [ ] Risk levels are color-coded:
  - Low = Green
  - Medium = Yellow
  - High = Red

### Dashboard Page
- [ ] Visit `http://localhost:3000/dashboard`
- [ ] Page loads without errors
- [ ] Shows 4 stat cards:
  - Total Patients (should be > 0 after assessment)
  - Total Assessments (should be > 0)
  - High Risk Patients
  - Avg Risk Score
- [ ] Risk Distribution section shows:
  - Low Risk count (green)
  - Medium Risk count (yellow)
  - High Risk count (red)
- [ ] Recent Assessments table shows:
  - Patient names
  - Dates
  - Risk scores
  - Color-coded risk badges
- [ ] If no assessments, shows "No assessments yet" message
- [ ] After creating assessment, table shows the new entry
- [ ] Refresh button works and reloads data

---

## 🔄 Integration Tests

### Complete Flow Test
- [ ] Start with empty database (or note current counts)
- [ ] Go to `/assessment`
- [ ] Fill complete form
- [ ] Submit form
- [ ] Verify patient ID is generated
- [ ] Verify prediction results appear
- [ ] Go to `/dashboard`
- [ ] Verify Total Patients increased by 1
- [ ] Verify Total Assessments increased by 1
- [ ] Verify new assessment appears in Recent Assessments table
- [ ] Verify patient name matches what was entered
- [ ] Verify risk levels match prediction results

### Multiple Assessments Test
- [ ] Create 3 different assessments with different data
- [ ] Each should generate unique patient ID
- [ ] Dashboard should show all 3 in Recent Assessments
- [ ] Total counts should increase correctly
- [ ] Average risk score should update

### Error Handling Test
- [ ] Stop backend server
- [ ] Try to submit assessment form
- [ ] Error toast should appear
- [ ] Form should not crash
- [ ] Restart backend
- [ ] Form should work again

---

## 💾 Database Tests

### Verify Data Persistence
- [ ] Open database file: `backend_v2/healthcare_ai.db`
- [ ] Using SQLite browser or command line:
```sql
SELECT * FROM patients;
```
- [ ] Verify patients exist with correct data
- [ ] Check medical_conditions and family_history are stored
```sql
SELECT * FROM assessments;
```
- [ ] Verify assessments exist
- [ ] Verify patient_id matches patients table
- [ ] Verify all vitals are stored
- [ ] Verify all lab results are stored
- [ ] Verify risk predictions are stored
- [ ] Verify recommendations are stored

### Data Integrity
- [ ] Patient IDs are unique and auto-incrementing
- [ ] Assessment IDs are unique and auto-incrementing
- [ ] Foreign key relationship works (patient_id in assessments)
- [ ] Timestamps are correct
- [ ] No NULL values in required fields

---

## 🐛 Bug Checks

### Checkbox Bug (FIXED)
- [ ] ✅ Checkboxes are clickable
- [ ] ✅ Checkbox state updates visually
- [ ] ✅ Can select multiple checkboxes
- [ ] ✅ Can deselect checkboxes
- [ ] ✅ Checkbox state is included in form submission

### Patient ID Bug (FIXED)
- [ ] ✅ Patient ID is auto-generated by database
- [ ] ✅ Patient ID is returned in API response
- [ ] ✅ Patient ID is used in assessment creation

### Database Persistence Bug (FIXED)
- [ ] ✅ Data is saved to database
- [ ] ✅ Data persists after page refresh
- [ ] ✅ Dashboard shows real data from database

### Button Functionality (FIXED)
- [ ] ✅ "Analyze Risk" button works
- [ ] ✅ Form submission triggers API calls
- [ ] ✅ Loading states work correctly

### Dummy Data Bug (FIXED)
- [ ] ✅ No hardcoded/static data in frontend
- [ ] ✅ All data comes from API
- [ ] ✅ Dashboard uses real analytics

---

## 🎯 Performance Tests

### Loading Times
- [ ] Assessment form loads in < 2 seconds
- [ ] Dashboard loads in < 2 seconds
- [ ] Form submission completes in < 5 seconds
- [ ] No lag when typing in inputs
- [ ] No lag when clicking checkboxes

### Responsiveness
- [ ] Test on mobile viewport (375px width)
- [ ] Test on tablet viewport (768px width)
- [ ] Test on desktop viewport (1920px width)
- [ ] All elements are visible and usable
- [ ] No horizontal scrolling issues

---

## ✅ Final Verification

### Production Readiness
- [ ] No console errors in browser
- [ ] No errors in backend logs
- [ ] All API endpoints return correct status codes
- [ ] All forms validate correctly
- [ ] All buttons are functional
- [ ] All checkboxes work
- [ ] Database saves all data
- [ ] Dashboard shows real-time data
- [ ] Error messages are user-friendly
- [ ] Loading states provide feedback
- [ ] Success messages confirm actions

### Code Quality
- [ ] TypeScript types are correct
- [ ] No TypeScript errors
- [ ] No linting errors
- [ ] Code is well-organized
- [ ] API responses match schemas
- [ ] Error handling is comprehensive

---

## 🎉 Success Criteria

All items above should be checked ✅ for the application to be considered fully functional.

If any item fails, refer to the SETUP_GUIDE.md for troubleshooting steps.

---

## 📝 Test Results

**Date Tested:** _________________

**Tested By:** _________________

**Overall Status:** 
- [ ] ✅ All tests passed
- [ ] ⚠️ Some tests failed (document below)
- [ ] ❌ Major issues found

**Notes:**
_________________________________________________________________
_________________________________________________________________
_________________________________________________________________

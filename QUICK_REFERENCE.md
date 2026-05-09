# Healthcare AI - Quick Reference Card

## 🚀 Start the Application

### Windows
```bash
start.bat
```

### Linux/Mac
```bash
chmod +x start.sh
./start.sh
```

### Manual Start
```bash
# Terminal 1 - Backend
cd backend_v2
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python main.py

# Terminal 2 - Frontend
npm install
npm run dev
```

---

## 🌐 URLs

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:3000 | Main application |
| Backend | http://localhost:8000 | API server |
| API Docs | http://localhost:8000/docs | Interactive API documentation |
| Assessment | http://localhost:3000/assessment | Patient assessment form |
| Dashboard | http://localhost:3000/dashboard | Analytics dashboard |

---

## 📋 API Endpoints

### Patient Management
```bash
# Create patient
POST /api/v1/patients
Body: { "name": "John Doe", "age": 45, "gender": "male", ... }
Returns: { "patient_id": 1, ... }

# Get patient
GET /api/v1/patients/{id}
```

### Risk Prediction
```bash
# Get risk prediction
POST /api/v1/predict
Body: { "age": 45, "systolic_bp": 140, "glucose": 150, ... }
Returns: { "diabetes": {...}, "heart": {...}, "kidney": {...}, "overall_risk_score": 65 }
```

### Assessments
```bash
# Save assessment
POST /api/v1/assessments
Body: { "patient_id": 1, "systolic_bp": 140, ... }
Returns: { "assessment_id": 1, ... }

# Get all assessments
GET /api/v1/assessments?limit=50
```

### Analytics
```bash
# Get dashboard analytics
GET /api/v1/analytics
Returns: { "total_patients": 10, "total_assessments": 15, ... }
```

---

## 🧪 Testing

### Quick Test
```bash
cd backend_v2
python test_complete_flow.py
```

### Manual Test Flow
1. Visit http://localhost:3000/assessment
2. Fill in patient information
3. Enter vital signs and measurements
4. Select medical conditions (checkboxes)
5. Select family history (checkboxes)
6. Click "Analyze Risk"
7. View results
8. Go to dashboard to see updated data

---

## 🗄️ Database

### Location
```
backend_v2/healthcare_ai.db
```

### View Data
```bash
cd backend_v2
sqlite3 healthcare_ai.db

# View patients
SELECT * FROM patients;

# View assessments
SELECT * FROM assessments;

# Exit
.exit
```

### Reset Database
```bash
cd backend_v2
rm healthcare_ai.db
python main.py  # Will recreate tables
```

---

## 🐛 Troubleshooting

### Backend won't start
```bash
cd backend_v2
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python create_dummy_models.py
python main.py
```

### Frontend won't start
```bash
npm install
npm run dev
```

### CORS errors
- Check backend is running on port 8000
- Check `backend_v2/utils/config.py` has `http://localhost:3000` in ALLOWED_ORIGINS

### Database errors
```bash
cd backend_v2
rm healthcare_ai.db
python main.py
```

### Models not loading
```bash
cd backend_v2
python create_dummy_models.py
```

---

## 📊 Form Fields Reference

### Required Fields (*)
- Patient Name
- Age (1-130)
- Systolic BP (60-250 mmHg)
- Diastolic BP (40-150 mmHg)
- Heart Rate (30-200 bpm)
- Height (50-250 cm)
- Weight (20-500 kg)
- Glucose (50-400 mg/dL)
- Cholesterol (100-400 mg/dL)

### Optional Fields
- Temperature (default: 98.6°F)
- Respiratory Rate (default: 16)
- HbA1c (default: 5.5%)
- Creatinine (default: 1.0 mg/dL)

### Dropdowns
- Gender: Male, Female, Other
- Smoking Status: Never, Former, Current
- Alcohol: None, Moderate, Heavy
- Physical Activity: Low, Moderate, High

### Checkboxes
- Medical Conditions: diabetes, hypertension, heart_disease, kidney_disease, asthma, cancer
- Family History: diabetes, heart_disease, hypertension, stroke, cancer, kidney_disease

---

## 🎨 Risk Levels

| Level | Score Range | Color | Action |
|-------|-------------|-------|--------|
| Low | 0-33 | Green | Routine monitoring |
| Medium | 34-66 | Yellow | Increased monitoring |
| High | 67-100 | Red | Immediate attention |

---

## 📝 Common Tasks

### Create a Patient Assessment
1. Go to `/assessment`
2. Fill all required fields
3. Select relevant checkboxes
4. Click "Analyze Risk"
5. View results

### View Dashboard
1. Go to `/dashboard`
2. See total patients and assessments
3. View risk distribution
4. Check recent assessments table

### Test API Directly
1. Go to http://localhost:8000/docs
2. Click on any endpoint
3. Click "Try it out"
4. Enter test data
5. Click "Execute"

### Export Data
```bash
cd backend_v2
sqlite3 healthcare_ai.db
.mode csv
.output patients.csv
SELECT * FROM patients;
.output assessments.csv
SELECT * FROM assessments;
.quit
```

---

## 🔑 Key Files

| File | Purpose |
|------|---------|
| `app/assessment/page.tsx` | Assessment form |
| `app/dashboard/page.tsx` | Dashboard |
| `backend_v2/main.py` | Backend entry point |
| `backend_v2/api/routes.py` | API endpoints |
| `backend_v2/database/connection.py` | Database manager |
| `app/api/backend/*/route.ts` | Next.js API proxies |

---

## 📞 Support

### Documentation
- `SETUP_GUIDE.md` - Complete setup instructions
- `TESTING_CHECKLIST.md` - Testing guide
- `IMPLEMENTATION_SUMMARY.md` - Technical details

### Logs
- Backend: Check terminal running `python main.py`
- Frontend: Check terminal running `npm run dev`
- Browser: Open DevTools Console (F12)

---

## ✅ Health Check

```bash
# Backend health
curl http://localhost:8000/health

# Should return:
{
  "status": "healthy",
  "version": "2.0.0",
  "models": "loaded"
}
```

---

## 🎯 Success Indicators

- ✅ Backend shows "✅ All models loaded successfully"
- ✅ Frontend shows no console errors
- ✅ Can create patient and get patient_id
- ✅ Checkboxes are clickable
- ✅ Form submission works
- ✅ Dashboard shows real data
- ✅ Database file exists and has data

---

**Quick Help:** If stuck, run `python backend_v2/test_complete_flow.py` to verify backend is working correctly.

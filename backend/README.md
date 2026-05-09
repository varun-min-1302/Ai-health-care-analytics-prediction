# AI Healthcare Analytics Platform - Backend API

A production-ready FastAPI backend for disease risk prediction with explainability, supporting diabetes, heart disease, and kidney disease risk assessment.

## 🚀 Features

- **Multi-Disease Risk Prediction**: Diabetes, Heart Disease, Kidney Disease
- **Real-time Risk Analysis**: Fast predictions (<2 seconds)
- **Explainability**: Feature importance analysis with patient-specific context
- **Risk Classification**: Low/Medium/High risk levels with color coding
- **Dashboard Analytics**: Patient statistics and trends
- **Report Generation**: Comprehensive patient reports with recommendations
- **Production Ready**: Error handling, logging, validation, CORS support

## 📋 Tech Stack

- **Python 3.8+**
- **FastAPI** - Modern, fast web framework
- **scikit-learn / XGBoost** - ML models
- **Pandas / NumPy** - Data processing
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

## 🛠️ Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd healthcare-analytics-backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create models directory**
```bash
mkdir -p models
```

5. **Run the application**
```bash
python main.py
```

## 📁 Project Structure

```
backend/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── models/                # ML model files
│   ├── diabetes_model.pkl
│   ├── heart_model.pkl
│   └── kidney_model.pkl
├── schemas/               # Pydantic schemas
│   └── patient.py
└── utils/                 # Utility functions
    ├── preprocess.py      # Data preprocessing
    ├── risk_logic.py      # Risk classification
    └── explain.py         # Model explainability
```

## 🌐 API Endpoints

### Base URL: `http://localhost:8000`

### 1. Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "models_loaded": 3,
  "predictions_made": 1247
}
```

### 2. Predict Disease Risks
```http
POST /predict
```

**Request Body:**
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
  "smoking_status": "former"
}
```

**Response:**
```json
{
  "patient_id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2024-01-15T10:30:00Z",
  "diabetes": {
    "probability": 0.67,
    "risk_level": "High",
    "color": "red",
    "top_factors": [
      {
        "feature": "Blood Glucose",
        "importance": 0.24,
        "impact": "increase",
        "value": 150
      }
    ]
  },
  "heart": {
    "probability": 0.45,
    "risk_level": "Medium", 
    "color": "yellow",
    "top_factors": [...]
  },
  "kidney": {
    "probability": 0.23,
    "risk_level": "Low",
    "color": "green",
    "top_factors": [...]
  },
  "overall_risk": "Medium",
  "recommendations": [
    "Implement lifestyle modifications including regular exercise",
    "Monitor blood glucose levels twice daily"
  ]
}
```

### 3. Dashboard Analytics
```http
GET /dashboard
```

**Response:**
```json
{
  "total_patients": 1247,
  "high_risk_count": 234,
  "average_risk": 0.42,
  "weekly_predictions": [45, 52, 38, 61, 49, 58, 67],
  "recent_predictions": [...]
}
```

### 4. Generate Report
```http
POST /generate-report
```

**Request Body:**
```json
{
  "patient_id": "550e8400-e29b-41d4-a716-446655440000",
  "include_recommendations": true,
  "format": "json"
}
```

**Response:**
```json
{
  "report_id": "report_550e8400-e29b-41d4-a716",
  "patient_summary": {...},
  "risk_analysis": {...},
  "recommendations": [...],
  "downloadable_data": {...}
}
```

## 🧠 Model Architecture

### Feature Engineering

**Diabetes Model Features:**
- Age, BMI, Glucose, HbA1c
- Average Blood Pressure, Cholesterol
- Glucose/HbA1c ratio, BMI indicator, Age indicator

**Heart Disease Model Features:**
- Age, Gender, BMI
- Systolic/Diastolic BP, Cholesterol
- Smoking status, Heart rate
- Pulse pressure, Mean arterial pressure
- Age×BMI interaction, Hypertension indicator

**Kidney Disease Model Features:**
- Age, BMI, Glucose, Creatinine
- Blood pressure, Heart rate
- Estimated GFR, Glucose/Creatinine ratio
- BP category, Age category

### Risk Classification

- **Low Risk**: Probability < 0.35 (Green)
- **Medium Risk**: 0.35 ≤ Probability < 0.65 (Yellow)
- **High Risk**: Probability ≥ 0.65 (Red)

### Explainability

- Feature importance using model coefficients/importances
- Patient-specific impact analysis
- Top 3 contributing factors per disease
- Direction of impact (increase/decrease risk)

## 📊 Performance Metrics

- **Response Time**: < 2 seconds
- **Model Loading**: Once at startup
- **Memory Usage**: ~500MB with 3 models
- **Concurrent Requests**: 100+ supported

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Model directory
MODEL_DIR=./models

# Optional: Log level
LOG_LEVEL=INFO

# Optional: API host/port
HOST=0.0.0.0
PORT=8000
```

## 🧪 Testing

### Run Tests
```bash
pytest
```

### Example Test Request
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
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
  }'
```

## 📝 API Documentation

Interactive API documentation available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🚀 Deployment

### Docker (Recommended)
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Production Server
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 🔒 Security Features

- **Input Validation**: Pydantic schemas with type checking
- **CORS Support**: Configurable cross-origin requests
- **Error Handling**: Sanitized error messages
- **Rate Limiting**: Can be added with middleware

## 📈 Monitoring

### Logging
- Structured logging with timestamps
- Error tracking and performance metrics
- Model loading and prediction logs

### Health Checks
- `/health` endpoint for monitoring
- Model status verification
- Performance metrics

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Add tests for new features
4. Submit pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For issues and questions:
- Create GitHub issue
- Check API documentation at `/docs`
- Review logs for error details

## 🔄 Version History

- **v1.0.0**: Initial release with multi-disease prediction
- Future: Enhanced explainability, more diseases, integration capabilities

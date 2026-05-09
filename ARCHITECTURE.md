# Healthcare AI Web App - System Architecture

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                     http://localhost:3000                        │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP Requests
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                    NEXT.JS FRONTEND                              │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  Pages                                                      │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │ │
│  │  │  Landing     │  │  Assessment  │  │  Dashboard   │    │ │
│  │  │  page.tsx    │  │  page.tsx    │  │  page.tsx    │    │ │
│  │  └──────────────┘  └──────┬───────┘  └──────┬───────┘    │ │
│  └─────────────────────────────┼──────────────────┼───────────┘ │
│                                │                  │              │
│  ┌─────────────────────────────▼──────────────────▼───────────┐ │
│  │  Next.js API Routes (Proxy Layer)                          │ │
│  │  /app/api/backend/                                          │ │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │ │
│  │  │  patients/   │ │ assessments/ │ │  analytics/  │       │ │
│  │  │  route.ts    │ │  route.ts    │ │  route.ts    │       │ │
│  │  └──────────────┘ └──────────────┘ └──────────────┘       │ │
│  └─────────────────────────────────────────────────────────────┘ │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP/JSON
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                    FASTAPI BACKEND                               │
│                  http://localhost:8000                           │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  API Routes (/api/v1/)                                       ││
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       ││
│  │  │ patients │ │ predict  │ │assessments│ │analytics │       ││
│  │  │  .py     │ │ routes.py│ │  .py      │ │  .py     │       ││
│  │  └────┬─────┘ └────┬─────┘ └────┬──────┘ └────┬─────┘       ││
│  └───────┼────────────┼────────────┼──────────────┼─────────────┘│
│          │            │            │              │              │
│  ┌───────▼────────────▼────────────▼──────────────▼─────────┐   │
│  │              Services Layer                               │   │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐     │   │
│  │  │ Prediction   │ │ Risk         │ │ Recommendation│     │   │
│  │  │ Service      │ │ Service      │ │ Service       │     │   │
│  │  └──────┬───────┘ └──────────────┘ └──────────────┘     │   │
│  └─────────┼──────────────────────────────────────────────────┘   │
│            │                                                      │
│  ┌─────────▼──────────┐         ┌──────────────────────────┐    │
│  │   Model Loader     │         │   Database Manager       │    │
│  │  ┌──────────────┐  │         │  (Singleton Pattern)     │    │
│  │  │ Diabetes     │  │         │                          │    │
│  │  │ Model (.pkl) │  │         │  ┌────────────────────┐  │    │
│  │  ├──────────────┤  │         │  │ create_patient()   │  │    │
│  │  │ Heart        │  │         │  │ create_assessment()│  │    │
│  │  │ Model (.pkl) │  │         │  │ get_analytics()    │  │    │
│  │  ├──────────────┤  │         │  └────────────────────┘  │    │
│  │  │ Kidney       │  │         └────────────┬─────────────┘    │
│  │  │ Model (.pkl) │  │                      │                  │
│  │  └──────────────┘  │                      │                  │
│  └────────────────────┘                      │                  │
└─────────────────────────────────────────────┼──────────────────┘
                                              │
                                              │ SQL Queries
                                              │
┌─────────────────────────────────────────────▼──────────────────┐
│                    SQLITE DATABASE                              │
│                  healthcare_ai.db                               │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  patients                                                    ││
│  │  ┌────┬──────┬─────┬────────┬──────────────┬──────────────┐││
│  │  │ id │ name │ age │ gender │ medical_cond │ family_hist  │││
│  │  ├────┼──────┼─────┼────────┼──────────────┼──────────────┤││
│  │  │ 1  │ John │ 45  │ male   │ hypertension │ diabetes     │││
│  │  │ 2  │ Jane │ 52  │ female │ diabetes     │ heart_disease│││
│  │  └────┴──────┴─────┴────────┴──────────────┴──────────────┘││
│  └─────────────────────────────────────────────────────────────┘│
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  assessments                                                 ││
│  │  ┌────┬────────────┬────────┬─────────┬──────────┬────────┐││
│  │  │ id │ patient_id │ bp     │ glucose │ risk_lvl │ score  │││
│  │  ├────┼────────────┼────────┼─────────┼──────────┼────────┤││
│  │  │ 1  │ 1          │ 140/90 │ 150     │ High     │ 67     │││
│  │  │ 2  │ 2          │ 130/85 │ 180     │ High     │ 72     │││
│  │  └────┴────────────┴────────┴─────────┴──────────┴────────┘││
│  └─────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Data Flow: Create Assessment

### Step-by-Step Process

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: User Fills Form                                         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: User Clicks "Analyze Risk"                              │
│  - Form validates inputs                                         │
│  - Loading spinner appears                                       │
│  - Button disabled                                               │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: Create Patient                                          │
│  Frontend → POST /api/backend/patients                           │
│           → POST /api/v1/patients (FastAPI)                      │
│           → db.create_patient()                                  │
│           → INSERT INTO patients                                 │
│           ← Returns patient_id = 1                               │
│           ← Toast: "Patient created with ID: 1"                  │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Get Risk Prediction                                     │
│  Frontend → POST /api/backend/predict                            │
│           → POST /api/v1/predict (FastAPI)                       │
│           → prediction_service.predict_all_diseases()            │
│           → ML Models process data                               │
│           → risk_service.classify_risk()                         │
│           ← Returns:                                             │
│              {                                                   │
│                diabetes: { probability: 0.67, risk: "High" }    │
│                heart: { probability: 0.45, risk: "Medium" }     │
│                kidney: { probability: 0.23, risk: "Low" }       │
│                overall_risk_score: 65                            │
│                recommendations: [...]                            │
│              }                                                   │
│           ← Toast: "Risk analysis completed!"                    │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: Save Assessment                                         │
│  Frontend → POST /api/backend/assessments                        │
│           → POST /api/v1/assessments (FastAPI)                   │
│           → db.create_assessment()                               │
│           → INSERT INTO assessments                              │
│              (patient_id=1, vitals, labs, predictions)           │
│           ← Returns assessment_id = 1                            │
│           ← Toast: "Assessment saved to database!"               │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: Display Results                                         │
│  - Show risk cards (color-coded)                                │
│  - Display overall risk score                                    │
│  - List recommendations                                          │
│  - Enable navigation to dashboard                                │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 Dashboard Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│ User visits /dashboard                                           │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ Frontend → GET /api/backend/analytics                            │
│          → GET /api/v1/analytics (FastAPI)                       │
│          → db.get_analytics()                                    │
│          → Queries:                                              │
│             SELECT COUNT(*) FROM patients                        │
│             SELECT COUNT(*) FROM assessments                     │
│             SELECT AVG(overall_risk_score) FROM assessments      │
│             SELECT risk_level, COUNT(*) FROM assessments         │
│             SELECT * FROM assessments ORDER BY created_at DESC   │
│          ← Returns:                                              │
│             {                                                    │
│               total_patients: 15,                                │
│               total_assessments: 23,                             │
│               average_risk_score: 42.5,                          │
│               risk_distribution: {                               │
│                 Low: 10, Medium: 8, High: 5                      │
│               },                                                 │
│               recent_assessments: [...]                          │
│             }                                                    │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ Dashboard Updates                                                │
│  - Stats cards show real numbers                                 │
│  - Risk distribution chart updates                               │
│  - Recent assessments table populates                            │
│  - All data is live from database                                │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🗂️ File Structure

```
healthcare-ai-app/
│
├── app/                          # Next.js Frontend
│   ├── api/
│   │   └── backend/              # API Proxy Routes
│   │       ├── patients/
│   │       │   └── route.ts      # Patient API proxy
│   │       ├── assessments/
│   │       │   └── route.ts      # Assessment API proxy
│   │       ├── analytics/
│   │       │   └── route.ts      # Analytics API proxy
│   │       └── predict/
│   │           └── route.ts      # Prediction API proxy
│   │
│   ├── assessment/
│   │   └── page.tsx              # Assessment Form (FIXED)
│   │
│   ├── dashboard/
│   │   └── page.tsx              # Dashboard (Real Data)
│   │
│   ├── layout.tsx                # Root Layout (+ Toaster)
│   └── page.tsx                  # Landing Page
│
├── backend_v2/                   # FastAPI Backend
│   ├── api/
│   │   ├── routes.py             # Main API routes
│   │   ├── patients.py           # Patient endpoints
│   │   ├── assessments.py        # Assessment endpoints
│   │   └── analytics.py          # Analytics endpoints
│   │
│   ├── database/
│   │   └── connection.py         # Database Manager
│   │
│   ├── models/
│   │   ├── diabetes_model.pkl    # ML Model
│   │   ├── heart_model.pkl       # ML Model
│   │   └── kidney_model.pkl      # ML Model
│   │
│   ├── services/
│   │   ├── prediction_service.py # Prediction logic
│   │   ├── risk_service.py       # Risk classification
│   │   └── recommendation_service.py
│   │
│   ├── main.py                   # FastAPI Entry Point
│   ├── healthcare_ai.db          # SQLite Database
│   └── test_complete_flow.py     # Integration Tests
│
├── components/                   # React Components
│   ├── ui/                       # Shadcn UI Components
│   ├── dashboard-card.tsx
│   ├── stats-card.tsx
│   └── risk-badge.tsx
│
├── SETUP_GUIDE.md               # Setup Instructions
├── TESTING_CHECKLIST.md         # Testing Guide
├── IMPLEMENTATION_SUMMARY.md    # Technical Details
├── QUICK_REFERENCE.md           # Quick Commands
├── FIXED_AND_READY.md           # Status Document
└── ARCHITECTURE.md              # This File
```

---

## 🔐 Security & Validation

```
┌─────────────────────────────────────────────────────────────────┐
│ Frontend Validation (Zod)                                        │
│  - Type checking                                                 │
│  - Range validation (age: 0-130, BP: 60-250, etc.)              │
│  - Required field checks                                         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ Backend Validation (Pydantic)                                    │
│  - Schema validation                                             │
│  - Type coercion                                                 │
│  - Business logic validation                                     │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ Database Constraints                                             │
│  - NOT NULL constraints                                          │
│  - Foreign key constraints                                       │
│  - Data type enforcement                                         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Key Design Patterns

### 1. Singleton Pattern
- **DatabaseManager**: Single instance for all database operations
- **ModelLoader**: Single instance for ML models

### 2. Repository Pattern
- Database operations abstracted in DatabaseManager
- Clean separation between data access and business logic

### 3. Service Layer Pattern
- Business logic in services (prediction, risk, recommendation)
- Controllers (API routes) stay thin

### 4. Proxy Pattern
- Next.js API routes proxy requests to FastAPI
- Enables server-side API calls and CORS handling

### 5. Controlled Components (React)
- Form inputs managed by React state
- Checkboxes use controlled component pattern

---

## 🚀 Performance Optimizations

### Frontend
- Lazy loading of charts
- Code splitting by route
- Optimized bundle size
- React 19 concurrent features

### Backend
- Async/await for non-blocking I/O
- Connection pooling (context manager)
- Model loaded once at startup
- Efficient SQL queries

### Database
- Indexed primary keys
- Foreign key relationships
- Optimized queries with JOINs

---

## 📈 Scalability Considerations

### Current (Development)
- SQLite database
- Single server instance
- In-memory model loading

### Future (Production)
- PostgreSQL for concurrent access
- Load balancer for multiple instances
- Redis for caching
- Model serving with TensorFlow Serving
- Kubernetes for orchestration

---

## 🔄 State Management

```
Frontend State:
├── Local Component State (useState)
│   ├── Form data
│   ├── Loading states
│   ├── Error states
│   └── Results
│
├── Theme State (next-themes)
│   └── Dark/Light mode
│
└── No Global State Library
    (Not needed for current complexity)

Backend State:
├── Application State
│   ├── Model loader (singleton)
│   └── Database connection (singleton)
│
└── Request State
    └── Per-request data (FastAPI dependency injection)
```

---

## 🎨 UI Component Hierarchy

```
App
├── Layout
│   ├── ThemeProvider
│   ├── ErrorBoundary
│   └── Toaster
│
├── Landing Page
│   └── Marketing Components
│
├── Assessment Page
│   ├── Form Sections
│   │   ├── Patient Info
│   │   ├── Vital Signs
│   │   ├── Body Measurements
│   │   ├── Lab Results
│   │   ├── Lifestyle Factors
│   │   ├── Medical Conditions (Checkboxes)
│   │   └── Family History (Checkboxes)
│   │
│   └── Results Display
│       ├── Risk Cards
│       ├── Overall Score
│       └── Recommendations
│
└── Dashboard Page
    ├── Stats Cards
    ├── Risk Distribution
    └── Recent Assessments Table
```

---

## 🔧 Technology Stack

### Frontend
- **Framework**: Next.js 16 (App Router)
- **UI Library**: React 19
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Components**: Shadcn/ui
- **Validation**: Zod
- **Forms**: React Hook Form
- **Notifications**: Sonner
- **Charts**: Recharts

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.8+
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **ML**: Scikit-learn
- **Validation**: Pydantic
- **CORS**: FastAPI middleware

### DevOps
- **Package Manager**: npm/pnpm
- **Python Env**: venv
- **Testing**: pytest (backend), manual (frontend)
- **API Docs**: Swagger/OpenAPI

---

This architecture provides a solid foundation for a production-ready healthcare AI application with clear separation of concerns, proper data flow, and scalability considerations.

"""
SQLite database connection manager
"""

import sqlite3
from contextlib import contextmanager
import logging
from typing import Optional, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

# Database configuration
DB_PATH = "healthcare_ai.db"

class DatabaseManager:
    """Database connection manager singleton"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.initialized = True
            self._create_tables()
    
    def _get_connection(self):
        """Get database connection"""
        try:
            conn = sqlite3.connect(DB_PATH)
            conn.row_factory = sqlite3.Row
            return conn
        except Exception as e:
            logger.error(f"Database connection error: {e}")
            raise
    
    @contextmanager
    def get_cursor(self, commit: bool = False):
        """Get database cursor with automatic commit/rollback"""
        conn = None
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            yield cursor
            if commit:
                conn.commit()
        except Exception as e:
            if conn:
                conn.rollback()
            logger.error(f"Database error: {e}")
            raise
        finally:
            if conn:
                conn.close()
    
    def _create_tables(self):
        """Create database tables if they don't exist"""
        try:
            with self.get_cursor(commit=True) as cursor:
                # Create patients table with UUID-based patient_id
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS patients (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        patient_id TEXT UNIQUE NOT NULL,
                        name TEXT NOT NULL,
                        age INTEGER NOT NULL,
                        gender TEXT NOT NULL,
                        smoking_status TEXT,
                        alcohol_consumption TEXT,
                        physical_activity TEXT,
                        medical_conditions TEXT,
                        family_history TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # Create assessments table with UUID-based IDs
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS assessments (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        assessment_id TEXT UNIQUE NOT NULL,
                        patient_id TEXT NOT NULL,
                        systolic_bp REAL NOT NULL,
                        diastolic_bp REAL NOT NULL,
                        heart_rate REAL NOT NULL,
                        temperature REAL NOT NULL,
                        respiratory_rate REAL NOT NULL,
                        height REAL NOT NULL,
                        weight REAL NOT NULL,
                        bmi REAL NOT NULL,
                        glucose REAL NOT NULL,
                        hba1c REAL NOT NULL,
                        cholesterol REAL NOT NULL,
                        creatinine REAL NOT NULL,
                        diabetes_probability REAL,
                        diabetes_risk_level TEXT,
                        heart_probability REAL,
                        heart_risk_level TEXT,
                        kidney_probability REAL,
                        kidney_risk_level TEXT,
                        overall_risk_score INTEGER,
                        recommendations TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                logger.info("✅ Database tables created successfully")
        except Exception as e:
            logger.error(f"Error creating tables: {e}")
    
    def create_patient(self, patient_data: Dict[str, Any]) -> str:
        """Create a new patient and return patient_id (UUID format)"""
        try:
            import uuid
            # Generate UUID-based patient ID in format PAT-XXXXXXXX
            patient_id = f"PAT-{str(uuid.uuid4())[:8].upper()}"
            
            with self.get_cursor(commit=True) as cursor:
                cursor.execute("""
                    INSERT INTO patients (patient_id, name, age, gender, smoking_status, alcohol_consumption, 
                                        physical_activity, medical_conditions, family_history)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    patient_id,
                    patient_data['name'],
                    patient_data['age'],
                    patient_data['gender'],
                    patient_data.get('smoking_status'),
                    patient_data.get('alcohol_consumption'),
                    patient_data.get('physical_activity'),
                    ','.join(patient_data.get('medical_conditions', [])),
                    ','.join(patient_data.get('family_history', []))
                ))
                
                logger.info(f"✅ Patient created with ID: {patient_id}")
                return patient_id
        except Exception as e:
            logger.error(f"Error creating patient: {e}")
            raise
    
    def create_assessment(self, assessment_data: Dict[str, Any]) -> str:
        """Create a new assessment and return assessment_id (UUID format)"""
        try:
            import uuid
            # Generate UUID-based assessment ID
            assessment_id = f"ASS-{str(uuid.uuid4())[:8].upper()}"
            
            with self.get_cursor(commit=True) as cursor:
                cursor.execute("""
                    INSERT INTO assessments (assessment_id, patient_id, systolic_bp, diastolic_bp, heart_rate, temperature,
                                            respiratory_rate, height, weight, bmi, glucose, hba1c, cholesterol,
                                            creatinine, diabetes_probability, diabetes_risk_level,
                                            heart_probability, heart_risk_level, kidney_probability,
                                            kidney_risk_level, overall_risk_score, recommendations)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    assessment_id,
                    assessment_data['patient_id'],
                    assessment_data['systolic_bp'],
                    assessment_data['diastolic_bp'],
                    assessment_data['heart_rate'],
                    assessment_data['temperature'],
                    assessment_data['respiratory_rate'],
                    assessment_data['height'],
                    assessment_data['weight'],
                    assessment_data['bmi'],
                    assessment_data['glucose'],
                    assessment_data['hba1c'],
                    assessment_data['cholesterol'],
                    assessment_data['creatinine'],
                    assessment_data.get('diabetes_probability'),
                    assessment_data.get('diabetes_risk_level'),
                    assessment_data.get('heart_probability'),
                    assessment_data.get('heart_risk_level'),
                    assessment_data.get('kidney_probability'),
                    assessment_data.get('kidney_risk_level'),
                    assessment_data['overall_risk_score'],
                    ','.join(assessment_data.get('recommendations', []))
                ))
                
                logger.info(f"✅ Assessment created with ID: {assessment_id}")
                return assessment_id
        except Exception as e:
            logger.error(f"Error creating assessment: {e}")
            raise
    
    def get_analytics(self) -> Dict[str, Any]:
        """Get dashboard analytics data"""
        try:
            with self.get_cursor() as cursor:
                # Get total patients
                cursor.execute("SELECT COUNT(*) as total FROM patients")
                total_patients = cursor.fetchone()['total']
                
                # Get total assessments
                cursor.execute("SELECT COUNT(*) as total FROM assessments")
                total_assessments = cursor.fetchone()['total']
                
                # Get risk distribution
                cursor.execute("""
                    SELECT diabetes_risk_level, COUNT(*) as count 
                    FROM assessments 
                    GROUP BY diabetes_risk_level
                """)
                risk_distribution = {row['diabetes_risk_level']: row['count'] for row in cursor.fetchall()}
                
                # Get average risk score
                cursor.execute("SELECT AVG(overall_risk_score) as avg_score FROM assessments")
                avg_risk_score = cursor.fetchone()['avg_score'] or 0
                
                # Get recent assessments
                cursor.execute("""
                    SELECT a.*, p.name as patient_name, p.age, p.gender
                    FROM assessments a
                    JOIN patients p ON a.patient_id = p.patient_id
                    ORDER BY a.created_at DESC
                    LIMIT 10
                """)
                recent_assessments = [dict(row) for row in cursor.fetchall()]
                
                return {
                    'total_patients': total_patients,
                    'total_assessments': total_assessments,
                    'risk_distribution': risk_distribution,
                    'average_risk_score': round(avg_risk_score, 1),
                    'recent_assessments': recent_assessments
                }
        except Exception as e:
            logger.error(f"Error getting analytics: {e}")
            raise
    
    def get_patient_assessments(self, patient_id: int) -> list:
        """Get all assessments for a specific patient"""
        try:
            with self.get_cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM assessments
                    WHERE patient_id = ?
                    ORDER BY created_at DESC
                """, (patient_id,))
                return [dict(row) for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"Error getting patient assessments: {e}")
            raise

# Global database instance
db = DatabaseManager()

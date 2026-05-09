"""
Migration script to upgrade database from integer IDs to UUID-based IDs
Run this ONCE if you have existing data in the database
"""

import sqlite3
import uuid
import sys

DB_PATH = "healthcare_ai.db"

def migrate_database():
    """Migrate existing database to UUID-based IDs"""
    
    print("🔄 Starting database migration to UUID-based IDs...")
    print(f"📁 Database: {DB_PATH}")
    print()
    
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Check if migration is needed
        cursor.execute("PRAGMA table_info(patients)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if 'patient_id' in columns and columns[columns.index('patient_id') + 1] == 'TEXT':
            print("✅ Database already migrated to UUID format!")
            conn.close()
            return
        
        print("📊 Backing up existing data...")
        
        # Get existing patients
        cursor.execute("SELECT * FROM patients")
        existing_patients = [dict(row) for row in cursor.fetchall()]
        
        # Get existing assessments
        cursor.execute("SELECT * FROM assessments")
        existing_assessments = [dict(row) for row in cursor.fetchall()]
        
        print(f"   Found {len(existing_patients)} patients")
        print(f"   Found {len(existing_assessments)} assessments")
        print()
        
        # Create mapping of old IDs to new UUIDs
        patient_id_mapping = {}
        
        print("🔨 Creating new tables with UUID support...")
        
        # Drop old tables
        cursor.execute("DROP TABLE IF EXISTS assessments")
        cursor.execute("DROP TABLE IF EXISTS patients")
        
        # Create new patients table with UUID
        cursor.execute("""
            CREATE TABLE patients (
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
        
        # Create new assessments table with UUID
        cursor.execute("""
            CREATE TABLE assessments (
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
        
        print("✅ New tables created")
        print()
        
        if existing_patients:
            print("📝 Migrating patients with new UUID-based IDs...")
            
            for patient in existing_patients:
                # Generate new UUID-based patient ID
                new_patient_id = f"PAT-{str(uuid.uuid4())[:8].upper()}"
                patient_id_mapping[patient['id']] = new_patient_id
                
                cursor.execute("""
                    INSERT INTO patients (patient_id, name, age, gender, smoking_status, 
                                        alcohol_consumption, physical_activity, 
                                        medical_conditions, family_history, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    new_patient_id,
                    patient['name'],
                    patient['age'],
                    patient['gender'],
                    patient.get('smoking_status'),
                    patient.get('alcohol_consumption'),
                    patient.get('physical_activity'),
                    patient.get('medical_conditions'),
                    patient.get('family_history'),
                    patient.get('created_at')
                ))
                
                print(f"   ✓ Migrated patient {patient['id']} → {new_patient_id}")
            
            print()
        
        if existing_assessments:
            print("📝 Migrating assessments with new UUID-based IDs...")
            
            for assessment in existing_assessments:
                # Generate new UUID-based assessment ID
                new_assessment_id = f"ASS-{str(uuid.uuid4())[:8].upper()}"
                
                # Get new patient_id from mapping
                old_patient_id = assessment['patient_id']
                new_patient_id = patient_id_mapping.get(old_patient_id)
                
                if not new_patient_id:
                    print(f"   ⚠️  Skipping assessment {assessment['id']} - patient not found")
                    continue
                
                cursor.execute("""
                    INSERT INTO assessments (assessment_id, patient_id, systolic_bp, diastolic_bp, 
                                            heart_rate, temperature, respiratory_rate, height, weight, 
                                            bmi, glucose, hba1c, cholesterol, creatinine, 
                                            diabetes_probability, diabetes_risk_level, 
                                            heart_probability, heart_risk_level, 
                                            kidney_probability, kidney_risk_level, 
                                            overall_risk_score, recommendations, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    new_assessment_id,
                    new_patient_id,
                    assessment['systolic_bp'],
                    assessment['diastolic_bp'],
                    assessment['heart_rate'],
                    assessment['temperature'],
                    assessment['respiratory_rate'],
                    assessment['height'],
                    assessment['weight'],
                    assessment['bmi'],
                    assessment['glucose'],
                    assessment['hba1c'],
                    assessment['cholesterol'],
                    assessment['creatinine'],
                    assessment.get('diabetes_probability'),
                    assessment.get('diabetes_risk_level'),
                    assessment.get('heart_probability'),
                    assessment.get('heart_risk_level'),
                    assessment.get('kidney_probability'),
                    assessment.get('kidney_risk_level'),
                    assessment.get('overall_risk_score'),
                    assessment.get('recommendations'),
                    assessment.get('created_at')
                ))
                
                print(f"   ✓ Migrated assessment {assessment['id']} → {new_assessment_id}")
            
            print()
        
        # Commit changes
        conn.commit()
        
        print("✅ Migration completed successfully!")
        print()
        print("📊 Summary:")
        print(f"   Patients migrated: {len(existing_patients)}")
        print(f"   Assessments migrated: {len(existing_assessments)}")
        print()
        print("🎉 Your database is now using UUID-based IDs!")
        print("   Patient IDs: PAT-XXXXXXXX")
        print("   Assessment IDs: ASS-XXXXXXXX")
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        print("   Rolling back changes...")
        conn.rollback()
        sys.exit(1)
    
    finally:
        conn.close()

if __name__ == "__main__":
    print()
    print("="*60)
    print("  DATABASE MIGRATION TO UUID-BASED IDS")
    print("="*60)
    print()
    print("⚠️  WARNING: This will modify your database!")
    print("   Make sure you have a backup before proceeding.")
    print()
    
    response = input("Do you want to continue? (yes/no): ").strip().lower()
    
    if response == 'yes':
        print()
        migrate_database()
    else:
        print()
        print("❌ Migration cancelled.")
        print()

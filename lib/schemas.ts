import { z } from 'zod'

export const patientAssessmentSchema = z.object({
  patientName: z.string().min(1, 'Patient name is required'),
  age: z.coerce.number().int().min(0).max(130, 'Age must be between 0-130'),
  systolic: z.coerce.number().min(60).max(200, 'Systolic BP must be between 60-200'),
  diastolic: z.coerce.number().min(40).max(130, 'Diastolic BP must be between 40-130'),
  heartRate: z.coerce.number().min(20).max(200, 'Heart rate must be between 20-200'),
  temperature: z.coerce.number().min(95).max(105, 'Temperature must be between 95-105°F'),
  respiratoryRate: z.coerce.number().min(8).max(60, 'Respiratory rate must be between 8-60'),
  height: z.coerce.number().min(1).max(300, 'Height must be between 1-300 cm'),
  weight: z.coerce.number().min(1).max(1100, 'Weight must be between 1-1100'),
  weightUnit: z.enum(['kg', 'lb']).default('kg'),
  medicalConditions: z.array(z.string()).optional(),
  familyHistory: z.array(z.string()).optional(),
})

export const labResultsSchema = z.object({
  glucose: z.coerce.number().min(0).max(500, 'Glucose must be valid'),
  cholesterol: z.coerce.number().min(0).max(600, 'Cholesterol must be valid'),
  hdl: z.coerce.number().min(0).max(150, 'HDL must be valid'),
  ldl: z.coerce.number().min(0).max(500, 'LDL must be valid'),
  triglycerides: z.coerce.number().min(0).max(1000, 'Triglycerides must be valid'),
  creatinine: z.coerce.number().min(0).max(10, 'Creatinine must be valid'),
})

export const reportGenerationSchema = z.object({
  patientId: z.string().min(1, 'Patient ID is required'),
  format: z.enum(['pdf', 'csv']),
  includeCharts: z.boolean().default(true),
  includeInsights: z.boolean().default(true),
})

export type PatientAssessmentInput = z.infer<typeof patientAssessmentSchema>
export type LabResultsInput = z.infer<typeof labResultsSchema>
export type ReportGenerationInput = z.infer<typeof reportGenerationSchema>

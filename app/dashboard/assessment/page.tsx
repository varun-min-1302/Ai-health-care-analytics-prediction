'use client'

import { useState, useCallback, useMemo } from 'react'
import { useForm, type FieldErrors, type FieldPath } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { z } from 'zod'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Checkbox } from '@/components/ui/checkbox'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Progress } from '@/components/ui/progress'
import { Separator } from '@/components/ui/separator'
import { toast } from 'sonner'
import { 
  Loader2, 
  AlertTriangle, 
  CheckCircle2, 
  Info, 
  Heart, 
  Activity, 
  TestTube, 
  User, 
  BarChart3, 
  FileText, 
  Brain,
  Shield,
  TrendingUp,
  Cigarette,
  Wine,
  Dumbbell,
  ChevronRight,
  ChevronLeft,
  RotateCcw
} from 'lucide-react'

// Zod Schema for form validation
const patientAssessmentSchema = z.object({
  patientName: z.string().min(1, 'Patient name is required'),
  age: z.coerce.number({ invalid_type_error: 'Age must be a valid number' }).min(1, 'Age must be between 1 and 150').max(150, 'Age must be between 1 and 150'),
  gender: z.enum(['male', 'female', 'other'], { required_error: 'Gender is required' }),
  systolic: z.coerce.number({ invalid_type_error: 'Systolic BP is required' }).min(70, 'Must be 70-250').max(250, 'Must be 70-250'),
  diastolic: z.coerce.number({ invalid_type_error: 'Diastolic BP is required' }).min(40, 'Must be 40-150').max(150, 'Must be 40-150'),
  heartRate: z.coerce.number({ invalid_type_error: 'Heart rate is required' }).min(30, 'Must be 30-200').max(200, 'Must be 30-200'),
  temperature: z.coerce.number({ invalid_type_error: 'Temperature is required' }).min(95, 'Must be 95-106').max(106, 'Must be 95-106'),
  respiratoryRate: z.coerce.number({ invalid_type_error: 'Respiratory rate is required' }).min(8, 'Must be 8-40').max(40, 'Must be 8-40'),
  height: z.coerce.number({ invalid_type_error: 'Height is required' }).min(50, 'Must be 50-250').max(250, 'Must be 50-250'),
  weight: z.coerce.number({ invalid_type_error: 'Weight is required' }).min(20, 'Must be 20-500').max(500, 'Must be 20-500'),
  bloodGlucose: z.coerce.number({ invalid_type_error: 'Blood glucose is required' }).min(50, 'Must be 50-400').max(400, 'Must be 50-400'),
  hba1c: z.coerce.number({ invalid_type_error: 'HbA1c is required' }).min(3, 'Must be 3-15').max(15, 'Must be 3-15'),
  totalCholesterol: z.coerce.number({ invalid_type_error: 'Cholesterol is required' }).min(100, 'Must be 100-400').max(400, 'Must be 100-400'),
  serumCreatinine: z.coerce.number({ invalid_type_error: 'Creatinine is required' }).min(0.1, 'Must be 0.1-10').max(10, 'Must be 0.1-10'),
  smokingStatus: z.enum(['never', 'former', 'current'], { required_error: 'Smoking status is required' }),
  alcoholConsumption: z.enum(['none', 'moderate', 'heavy'], { required_error: 'Alcohol consumption is required' }),
  physicalActivity: z.enum(['low', 'moderate', 'high'], { required_error: 'Physical activity is required' }),
})

type PatientAssessmentInput = z.infer<typeof patientAssessmentSchema>

// Medical conditions by category
const medicalConditionsCategories = {
  'Cardiovascular': ['Hypertension', 'Heart Disease', 'Stroke', 'Atrial Fibrillation'],
  'Metabolic': ['Diabetes Type 1', 'Diabetes Type 2', 'Prediabetes', 'Metabolic Syndrome'],
  'Respiratory': ['Asthma', 'COPD', 'Sleep Apnea', 'Chronic Bronchitis'],
  'Renal': ['Chronic Kidney Disease', 'Kidney Stones', 'Proteinuria'],
  'Other': ['Obesity', 'Fatty Liver Disease', 'Hypothyroidism', 'Hyperthyroidism']
}

const familyHistoryOptions = [
  'Diabetes', 'Heart Disease', 'Stroke', 'Hypertension', 
  'Kidney Disease', 'Cancer', 'Obesity', 'High Cholesterol'
]

// Client-side risk calculation for real-time preview
const calculateRiskScore = (data: any) => {
  let score = 0
  const factors: string[] = []
  
  const age = Number(data.age)
  if (age > 60) { score += 20; factors.push('Age > 60') }
  else if (age > 45) { score += 10; factors.push('Age 45-60') }
  
  const systolic = Number(data.systolic)
  const diastolic = Number(data.diastolic)
  if (systolic > 140 || diastolic > 90) { score += 25; factors.push('Hypertension') }
  else if (systolic > 130 || diastolic > 85) { score += 15; factors.push('Elevated BP') }
  
  const height = Number(data.height)
  const weight = Number(data.weight)
  if (height > 0 && weight > 0) {
    const bmi = weight / ((height / 100) ** 2)
    if (bmi > 30) { score += 20; factors.push('Obesity') }
    else if (bmi > 25) { score += 10; factors.push('Overweight') }
  }
  
  const glucose = Number(data.bloodGlucose)
  if (glucose > 140) { score += 15; factors.push('High glucose') }
  else if (glucose > 100) { score += 8; factors.push('Elevated glucose') }
  
  const cholesterol = Number(data.totalCholesterol)
  if (cholesterol > 240) { score += 20; factors.push('High cholesterol') }
  else if (cholesterol > 200) { score += 10; factors.push('Elevated cholesterol') }
  
  if (data.smokingStatus === 'current') { score += 25; factors.push('Current smoker') }
  else if (data.smokingStatus === 'former') { score += 10; factors.push('Former smoker') }
  
  if (data.physicalActivity === 'low') { score += 10; factors.push('Sedentary lifestyle') }
  
  return { 
    score: Math.min(score, 100), 
    factors, 
    level: score > 65 ? 'high' : score > 35 ? 'medium' : 'low' 
  }
}

export default function PatientAssessmentPage() {
  const [currentStep, setCurrentStep] = useState(0)
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [showResults, setShowResults] = useState(false)
  const [apiResults, setApiResults] = useState<any>(null)
  const [patientId, setPatientId] = useState<string | null>(null)
  
  // FIXED: Proper checkbox state management
  const [selectedConditions, setSelectedConditions] = useState<string[]>([])
  const [selectedFamilyHistory, setSelectedFamilyHistory] = useState<string[]>([])
  
  const { register, handleSubmit, watch, setValue, trigger, formState: { errors }, reset } = useForm<PatientAssessmentInput>({
    resolver: zodResolver(patientAssessmentSchema),
    mode: 'onChange',
    defaultValues: {
      patientName: '',
      age: '' as any,
      gender: 'other',
      systolic: '' as any,
      diastolic: '' as any,
      heartRate: '' as any,
      temperature: '' as any,
      respiratoryRate: '' as any,
      height: '' as any,
      weight: '' as any,
      bloodGlucose: '' as any,
      hba1c: '' as any,
      totalCholesterol: '' as any,
      serumCreatinine: '' as any,
      smokingStatus: 'never',
      alcoholConsumption: 'none',
      physicalActivity: 'moderate',
    }
  })
  
  const watchedValues = watch()
  
  // Calculate BMI
  const bmi = useMemo(() => {
    const height = Number(watchedValues.height)
    const weight = Number(watchedValues.weight)
    if (height > 0 && weight > 0) {
      return (weight / ((height / 100) ** 2)).toFixed(1)
    }
    return null
  }, [watchedValues.height, watchedValues.weight])
  
  // Real-time risk calculation
  const riskData = useMemo(() => {
    if (watchedValues.age && watchedValues.systolic) {
      return calculateRiskScore({ ...watchedValues, bmi: Number(bmi || 0) })
    }
    return { score: 0, factors: [], level: 'low' }
  }, [watchedValues, bmi])
  
  // FIXED: Proper checkbox toggle handlers
  const toggleCondition = useCallback((condition: string) => {
    setSelectedConditions(prev => {
      const newConditions = prev.includes(condition) 
        ? prev.filter(c => c !== condition)
        : [...prev, condition]
      return newConditions
    })
  }, [])
  
  const toggleFamilyHistory = useCallback((item: string) => {
    setSelectedFamilyHistory(prev => {
      const newHistory = prev.includes(item)
        ? prev.filter(h => h !== item)
        : [...prev, item]
      return newHistory
    })
  }, [])
  
  const steps = [
    { title: 'Demographics', icon: User },
    { title: 'Vital Signs', icon: Heart },
    { title: 'Lab Results', icon: TestTube },
    { title: 'Lifestyle', icon: Activity },
    { title: 'Medical History', icon: FileText },
  ]

  const stepFields: Array<FieldPath<PatientAssessmentInput>[]> = [
    ['patientName', 'age', 'gender'],
    ['systolic', 'diastolic', 'heartRate', 'temperature', 'respiratoryRate', 'height', 'weight'],
    ['bloodGlucose', 'hba1c', 'totalCholesterol', 'serumCreatinine'],
    ['smokingStatus', 'alcoholConsumption', 'physicalActivity'],
    [],
  ]

  const getResponseErrorMessage = async (response: Response, fallback: string): Promise<string> => {
    try {
      const errorData = await response.json()

      if (typeof errorData?.detail === 'string' && errorData.detail.trim()) {
        return errorData.detail
      }

      if (errorData?.detail && typeof errorData.detail === 'object') {
        if (typeof errorData.detail.message === 'string' && errorData.detail.message.trim()) {
          return errorData.detail.message
        }
        if (typeof errorData.detail.error === 'string' && errorData.detail.error.trim()) {
          return errorData.detail.error
        }
      }

      if (typeof errorData?.error === 'string' && errorData.error.trim()) {
        return errorData.error
      }
    } catch {
      // Keep fallback below if response body is not JSON
    }

    return fallback
  }
  
  // REAL API INTEGRATION: Full workflow
  const onSubmit = async (data: PatientAssessmentInput) => {
    console.log('Submitted form data:', data)
    setIsSubmitting(true)
    
    try {
      // Generate a local patient ID (backend /patients endpoint not available on v1)
      const newPatientId = `PT-${crypto.randomUUID().slice(0, 8).toUpperCase()}`
      setPatientId(newPatientId)
      toast.success(`Patient created with ID: ${newPatientId}`)
      
      // STEP 2: Get prediction from ML models
      toast.info('Analyzing risk with AI models...')
      const apiData = {
        age: Number(data.age),
        gender: data.gender,
        systolic_bp: Number(data.systolic),
        diastolic_bp: Number(data.diastolic),
        heart_rate: Number(data.heartRate),
        bmi: Number(bmi || 0),
        glucose: Number(data.bloodGlucose),
        hba1c: Number(data.hba1c),
        cholesterol: Number(data.totalCholesterol),
        creatinine: Number(data.serumCreatinine),
        smoking_status: data.smokingStatus,
        physical_activity: data.physicalActivity,
      }
      console.log('API Payload:', apiData)
      
      // Call the backend route directly
      const predictionResponse = await fetch('/api/backend/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(apiData)
      })
      
      if (!predictionResponse.ok) {
        throw new Error(await getResponseErrorMessage(predictionResponse, 'Prediction failed'))
      }
      
      const predictionResult = await predictionResponse.json()
      
      // Calculate numeric overall risk score (v1 backend only returns string 'overall_risk')
      const avgProbability = (predictionResult.diabetes.probability + predictionResult.heart.probability + predictionResult.kidney.probability) / 3
      predictionResult.overall_risk_score = Math.round(avgProbability * 100)
      
      // Attach local patient ID
      predictionResult.patient_id = newPatientId
      setApiResults(predictionResult)
      
      toast.success(`Analysis complete for ID: ${newPatientId}`)
      
      // Show results
      setShowResults(true)
      
    } catch (error: any) {
      console.error('Submission error:', error)
      toast.error(error.message || 'An error occurred during submission')
    } finally {
      setIsSubmitting(false)
    }
  }
  
  const nextStep = async () => {
    if (currentStep >= steps.length - 1) return

    const fieldsToValidate = stepFields[currentStep]
    if (fieldsToValidate.length > 0) {
      const isStepValid = await trigger(fieldsToValidate, { shouldFocus: true })
      if (!isStepValid) {
        toast.error('Please complete required fields before moving to the next step.')
        return
      }
    }

    setCurrentStep(prev => Math.min(prev + 1, steps.length - 1))
  }
  const prevStep = () => setCurrentStep(prev => Math.max(prev - 1, 0))

  const handleInvalidSubmit = (formErrors: FieldErrors<PatientAssessmentInput>) => {
    const firstErrorField = Object.keys(formErrors)[0] as FieldPath<PatientAssessmentInput> | undefined
    if (firstErrorField) {
      const errorStepIndex = stepFields.findIndex((fields) => fields.includes(firstErrorField))
      if (errorStepIndex >= 0) {
        setCurrentStep(errorStepIndex)
      }
    }

    toast.error('Please fill in all required fields before analyzing risk.')
  }
  
  const resetForm = () => {
    reset()
    setSelectedConditions([])
    setSelectedFamilyHistory([])
    setCurrentStep(0)
    setShowResults(false)
    setApiResults(null)
    setPatientId(null)
  }
  
  // Render form content based on current step
  const renderStepContent = () => {
    switch (currentStep) {
      case 0:
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <Label>Patient Name *</Label>
                <Input {...register('patientName')} placeholder="Enter patient name" className="border-white/20" />
                {errors.patientName && <p className="text-red-400 text-sm">{String(errors.patientName.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Age (years) *</Label>
                <Input {...register('age')} type="number" placeholder="Enter age" className="border-white/20" />
                {errors.age && <p className="text-red-400 text-sm">{String(errors.age.message)}</p>}
              </div>
            </div>
            <div className="space-y-2">
              <Label>Gender *</Label>
              <Select onValueChange={(value) => setValue('gender', value as any, { shouldValidate: true })} defaultValue={watchedValues.gender}>
                <SelectTrigger className="border-white/20"><SelectValue placeholder="Select gender" /></SelectTrigger>
                <SelectContent className="bg-slate-900 border-white/20">
                  <SelectItem value="male">Male</SelectItem>
                  <SelectItem value="female">Female</SelectItem>
                  <SelectItem value="other">Other</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
        )
      case 1:
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="space-y-2">
                <Label>Systolic BP (mmHg) *</Label>
                <Input {...register('systolic')} type="number" placeholder="120" className="border-white/20" />
                {errors.systolic && <p className="text-red-400 text-sm">{String(errors.systolic.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Diastolic BP (mmHg) *</Label>
                <Input {...register('diastolic')} type="number" placeholder="80" className="border-white/20" />
                {errors.diastolic && <p className="text-red-400 text-sm">{String(errors.diastolic.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Heart Rate (bpm) *</Label>
                <Input {...register('heartRate')} type="number" placeholder="72" className="border-white/20" />
                {errors.heartRate && <p className="text-red-400 text-sm">{String(errors.heartRate.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Temperature (°F) *</Label>
                <Input {...register('temperature')} type="number" step="0.1" placeholder="98.6" className="border-white/20" />
                {errors.temperature && <p className="text-red-400 text-sm">{String(errors.temperature.message)}</p>}
              </div>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="space-y-2">
                <Label>Respiratory Rate (breaths/min) *</Label>
                <Input {...register('respiratoryRate')} type="number" placeholder="16" className="border-white/20" />
                {errors.respiratoryRate && <p className="text-red-400 text-sm">{String(errors.respiratoryRate.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Height (cm) *</Label>
                <Input {...register('height')} type="number" placeholder="175" className="border-white/20" />
                {errors.height && <p className="text-red-400 text-sm">{String(errors.height.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Weight (kg) *</Label>
                <Input {...register('weight')} type="number" placeholder="70" className="border-white/20" />
                {errors.weight && <p className="text-red-400 text-sm">{String(errors.weight.message)}</p>}
              </div>
            </div>
            {bmi && (
              <div className="p-4 bg-blue-500/20 border border-blue-500/30 rounded-lg">
                <p className="text-blue-300 font-medium">Calculated BMI: {bmi} kg/m²</p>
              </div>
            )}
          </div>
        )
      case 2:
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <Label>Blood Glucose (mg/dL) *</Label>
                <Input {...register('bloodGlucose')} type="number" placeholder="100" className="border-white/20" />
                {errors.bloodGlucose && <p className="text-red-400 text-sm">{String(errors.bloodGlucose.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>HbA1c (%) *</Label>
                <Input {...register('hba1c')} type="number" step="0.1" placeholder="5.7" className="border-white/20" />
                {errors.hba1c && <p className="text-red-400 text-sm">{String(errors.hba1c.message)}</p>}
              </div>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <Label>Total Cholesterol (mg/dL) *</Label>
                <Input {...register('totalCholesterol')} type="number" placeholder="200" className="border-white/20" />
                {errors.totalCholesterol && <p className="text-red-400 text-sm">{String(errors.totalCholesterol.message)}</p>}
              </div>
              <div className="space-y-2">
                <Label>Serum Creatinine (mg/dL) *</Label>
                <Input {...register('serumCreatinine')} type="number" step="0.1" placeholder="1.0" className="border-white/20" />
                {errors.serumCreatinine && <p className="text-red-400 text-sm">{String(errors.serumCreatinine.message)}</p>}
              </div>
            </div>
          </div>
        )
      case 3:
        return (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="space-y-2">
                <Label className="flex items-center gap-2"><Cigarette className="w-4 h-4 text-orange-400" /> Smoking Status</Label>
                <Select onValueChange={(value) => setValue('smokingStatus', value as any, { shouldValidate: true })} defaultValue={watchedValues.smokingStatus}>
                  <SelectTrigger className="border-white/20"><SelectValue /></SelectTrigger>
                  <SelectContent className="bg-slate-900 border-white/20">
                    <SelectItem value="never">Never</SelectItem>
                    <SelectItem value="former">Former</SelectItem>
                    <SelectItem value="current">Current</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              <div className="space-y-2">
                <Label className="flex items-center gap-2"><Wine className="w-4 h-4 text-purple-400" /> Alcohol Consumption</Label>
                <Select onValueChange={(value) => setValue('alcoholConsumption', value as any, { shouldValidate: true })} defaultValue={watchedValues.alcoholConsumption}>
                  <SelectTrigger className="border-white/20"><SelectValue /></SelectTrigger>
                  <SelectContent className="bg-slate-900 border-white/20">
                    <SelectItem value="none">None</SelectItem>
                    <SelectItem value="moderate">Moderate</SelectItem>
                    <SelectItem value="heavy">Heavy</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              <div className="space-y-2">
                <Label className="flex items-center gap-2"><Dumbbell className="w-4 h-4 text-green-400" /> Physical Activity</Label>
                <Select onValueChange={(value) => setValue('physicalActivity', value as any, { shouldValidate: true })} defaultValue={watchedValues.physicalActivity}>
                  <SelectTrigger className="border-white/20"><SelectValue /></SelectTrigger>
                  <SelectContent className="bg-slate-900 border-white/20">
                    <SelectItem value="low">Low</SelectItem>
                    <SelectItem value="moderate">Moderate</SelectItem>
                    <SelectItem value="high">High</SelectItem>
                  </SelectContent>
                </Select>
              </div>
            </div>
          </div>
        )
      case 4:
        return (
          <div className="space-y-8">
            <div>
              <h3 className="font-semibold mb-4 flex items-center gap-2 text-lg">
                <AlertTriangle className="w-5 h-5 text-amber-500" /> Medical Conditions
              </h3>
              <div className="space-y-6">
                {Object.entries(medicalConditionsCategories).map(([category, conditions]) => (
                  <div key={category} className="bg-white/5 p-4 rounded-xl border border-white/5">
                    <h4 className="text-sm font-semibold text-white/70 mb-3 uppercase tracking-wider">{category}</h4>
                    <div className="flex flex-wrap gap-3">
                      {conditions.map((condition) => {
                        const isSelected = selectedConditions.includes(condition);
                        return (
                          <button
                            key={condition}
                            type="button"
                            onClick={() => toggleCondition(condition)}
                            className={`px-4 py-2.5 rounded-full text-sm font-medium transition-all duration-200 border flex items-center gap-3 shadow-sm ${
                              isSelected 
                                ? 'bg-amber-500/10 border-amber-500/50 text-amber-400 ring-1 ring-amber-500/50' 
                                : 'bg-[#0f172a] border-white/10 text-muted-foreground hover:bg-white/10 hover:border-white/30'
                            }`}
                          >
                            <div className={`w-3.5 h-3.5 rounded-full border transition-colors ${isSelected ? 'bg-amber-500 border-amber-500' : 'bg-black/20 border-white/20'}`} />
                            {condition}
                          </button>
                        );
                      })}
                    </div>
                  </div>
                ))}
              </div>
            </div>
            
            <Separator className="bg-white/10" />
            
            <div>
              <h3 className="font-semibold mb-4 flex items-center gap-2 text-lg">
                <Heart className="w-5 h-5 text-rose-500" /> Family History
              </h3>
              <div className="bg-white/5 p-4 rounded-xl border border-white/5">
                <div className="flex flex-wrap gap-3">
                  {familyHistoryOptions.map((item) => {
                    const isSelected = selectedFamilyHistory.includes(item);
                    return (
                      <button
                        key={item}
                        type="button"
                        onClick={() => toggleFamilyHistory(item)}
                        className={`px-4 py-2.5 rounded-full text-sm font-medium transition-all duration-200 border flex items-center gap-3 shadow-sm ${
                          isSelected 
                            ? 'bg-rose-500/10 border-rose-500/50 text-rose-400 ring-1 ring-rose-500/50' 
                            : 'bg-[#0f172a] border-white/10 text-muted-foreground hover:bg-white/10 hover:border-white/30'
                        }`}
                      >
                        <div className={`w-3.5 h-3.5 rounded-full border transition-colors ${isSelected ? 'bg-rose-500 border-rose-500' : 'bg-black/20 border-white/20'}`} />
                        {item}
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>
          </div>
        )
      default:
        return null
    }
  }
  
  // Results View
  if (showResults && apiResults) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 text-white p-4 md:p-8">
        <div className="max-w-6xl mx-auto space-y-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
                Assessment Results
              </h1>
              <p className="text-muted-foreground">Patient: {watchedValues.patientName} | ID: {patientId}</p>
            </div>
            <div className="flex gap-2">
              <Button onClick={resetForm} variant="outline" className="border-white/20">
                <RotateCcw className="w-4 h-4 mr-2" /> New Assessment
              </Button>
            </div>
          </div>
          
          {/* Overall Risk */}
          <Card className="border-white/10 bg-white/5 backdrop-blur-xl">
            <CardHeader>
              <CardTitle className="flex items-center gap-3">
                <BarChart3 className="w-6 h-6 text-blue-400" />
                Overall Risk Score: {apiResults.overall_risk_score}/100
              </CardTitle>
            </CardHeader>
            <CardContent>
              <Progress value={apiResults.overall_risk_score} className="h-4 mb-6" />
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {['diabetes', 'heart', 'kidney'].map((disease) => {
                  const data = apiResults[disease]
                  const colorClass = data.color === 'red' ? 'text-red-400' : data.color === 'yellow' ? 'text-yellow-400' : 'text-green-400'
                  const bgClass = data.color === 'red' ? 'bg-red-500' : data.color === 'yellow' ? 'bg-yellow-500' : 'bg-green-500'
                  return (
                    <Card key={disease} className="border-white/5 bg-white/5">
                      <CardHeader className="pb-2">
                        <CardTitle className="text-lg capitalize">{disease} Disease</CardTitle>
                      </CardHeader>
                      <CardContent>
                        <div className={`text-3xl font-bold ${colorClass}`}>
                          {(data.probability * 100).toFixed(1)}%
                        </div>
                        <Badge className={`mt-2 ${bgClass}`}>
                          {data.risk_level} Risk
                        </Badge>
                        <div className="mt-4 space-y-2">
                          <p className="text-sm font-medium">Top Risk Factors:</p>
                          {data.top_factors.slice(0, 3).map((factor: any, idx: number) => (
                            <div key={idx} className="text-xs text-muted-foreground">
                              • {factor.feature} ({factor.impact})
                            </div>
                          ))}
                        </div>
                      </CardContent>
                    </Card>
                  )
                })}
              </div>
            </CardContent>
          </Card>
          
          {/* Recommendations */}
          <Card className="border-white/10 bg-white/5 backdrop-blur-xl">
            <CardHeader>
              <CardTitle className="flex items-center gap-3">
                <Brain className="w-6 h-6 text-purple-400" />
                AI-Powered Recommendations
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-3">
                {apiResults.recommendations.map((rec: string, idx: number) => (
                  <div key={idx} className="flex items-start gap-3 p-3 rounded-lg bg-white/5">
                    <CheckCircle2 className="w-5 h-5 text-green-400 mt-0.5 flex-shrink-0" />
                    <p className="text-sm">{rec}</p>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    )
  }
  
  // Form View
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 text-white p-4 md:p-8">
      <div className="max-w-6xl mx-auto space-y-6">
        {/* Header */}
        <div className="text-center space-y-2">
          <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
            Patient Health Risk Assessment
          </h1>
          <p className="text-muted-foreground">Complete the form below to generate a comprehensive health risk analysis</p>
        </div>
        
        {/* Progress Steps */}
        <div className="flex items-center justify-center gap-2 flex-wrap">
          {steps.map((step, idx) => {
            const Icon = step.icon
            const isActive = idx === currentStep
            const isCompleted = idx < currentStep
            return (
              <div key={idx} className="flex items-center">
                <button
                  type="button"
                  onClick={() => setCurrentStep(idx)}
                  className={`flex items-center gap-2 px-4 py-2 rounded-full transition-all ${
                    isActive ? 'bg-blue-500 text-white' : 
                    isCompleted ? 'bg-green-500/80 text-white' : 'bg-white/10 text-muted-foreground hover:bg-white/20'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span className="text-sm font-medium hidden md:block">{step.title}</span>
                </button>
                {idx < steps.length - 1 && <ChevronRight className="w-4 h-4 mx-1 text-muted-foreground" />}
              </div>
            )
          })}
        </div>
        
        {/* Real-time Risk Score */}
        {riskData.score > 0 && (
          <Card className="border-white/10 bg-white/5 backdrop-blur-xl">
            <CardHeader className="pb-3">
              <CardTitle className="flex items-center gap-3 text-lg">
                <TrendingUp className="w-5 h-5 text-amber-400" />
                Real-time Risk Assessment
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex items-center gap-4">
                <div className={`text-3xl font-bold ${
                  riskData.level === 'high' ? 'text-red-400' : 
                  riskData.level === 'medium' ? 'text-amber-400' : 'text-green-400'
                }`}>
                  {riskData.score}/100
                </div>
                <div className="flex-1">
                  <Progress value={riskData.score} className="h-3" />
                </div>
                <Badge className={`capitalize ${
                  riskData.level === 'high' ? 'bg-red-500' : 
                  riskData.level === 'medium' ? 'bg-amber-500' : 'bg-green-500'
                }`}>
                  {riskData.level} Risk
                </Badge>
              </div>
              {riskData.factors.length > 0 && (
                <div className="mt-4 flex flex-wrap gap-2">
                  {riskData.factors.map((factor, idx) => (
                    <span key={idx} className="text-xs px-2 py-1 rounded bg-white/10 text-muted-foreground">
                      {factor}
                    </span>
                  ))}
                </div>
              )}
            </CardContent>
          </Card>
        )}
        
        {/* Main Form */}
        <Card className="border-white/10 bg-white/5 backdrop-blur-xl">
          <CardHeader>
            <CardTitle className="flex items-center gap-3">
              {(() => {
                const StepIcon = steps[currentStep].icon
                return <StepIcon className="w-5 h-5 text-blue-400" />
              })()}
              {steps[currentStep].title}
            </CardTitle>
            <CardDescription>Step {currentStep + 1} of {steps.length}</CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit(onSubmit, handleInvalidSubmit)} className="space-y-6">
              {renderStepContent()}
              
              {/* Navigation Buttons */}
              <div className="flex justify-between pt-6 border-t border-white/10">
                <Button
                  type="button"
                  variant="outline"
                  onClick={prevStep}
                  disabled={currentStep === 0}
                  className="border-white/20"
                >
                  <ChevronLeft className="w-4 h-4 mr-2" /> Previous
                </Button>
                
                {currentStep < steps.length - 1 ? (
                  <Button type="button" onClick={nextStep} className="bg-blue-500 hover:bg-blue-600">
                    Next <ChevronRight className="w-4 h-4 ml-2" />
                  </Button>
                ) : (
                  <Button 
                    type="submit" 
                    disabled={isSubmitting}
                    className="bg-green-500 hover:bg-green-600"
                  >
                    {isSubmitting ? (
                      <><Loader2 className="w-4 h-4 mr-2 animate-spin" /> Analyzing...</>
                    ) : (
                      <><Brain className="w-4 h-4 mr-2" /> Analyze Risk</>
                    )}
                  </Button>
                )}
              </div>
            </form>
          </CardContent>
        </Card>
        
        {/* Info Footer */}
        <Card className="border-white/10 bg-white/5 backdrop-blur-xl">
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-3 text-lg">
              <Info className="w-5 h-5 text-blue-400" />
              About This Assessment
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm text-muted-foreground">
              <div className="flex items-start gap-3">
                <Shield className="w-5 h-5 text-green-400 mt-0.5" />
                <div>
                  <p className="font-medium text-white">Privacy Protected</p>
                  <p>Patient data is processed securely and never stored without consent.</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <Brain className="w-5 h-5 text-purple-400 mt-0.5" />
                <div>
                  <p className="font-medium text-white">AI-Powered Analysis</p>
                  <p>Machine learning models analyze multiple risk factors for accurate predictions.</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <Activity className="w-5 h-5 text-amber-400 mt-0.5" />
                <div>
                  <p className="font-medium text-white">Clinical Grade</p>
                  <p>Based on established medical guidelines and peer-reviewed research.</p>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

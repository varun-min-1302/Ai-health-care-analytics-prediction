'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Loader2, AlertCircle, CheckCircle2 } from 'lucide-react'
import { toast } from 'sonner'

export default function AssessmentPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<any>(null)

  // Form state
  const [formData, setFormData] = useState({
    patientName: '',
    age: '',
    gender: 'male',
    systolicBp: '',
    diastolicBp: '',
    heartRate: '',
    temperature: '98.6',
    respiratoryRate: '16',
    height: '',
    weight: '',
    glucose: '',
    hba1c: '5.5',
    cholesterol: '',
    creatinine: '1.0',
    smokingStatus: 'never',
    alcoholConsumption: 'none',
    physicalActivity: 'moderate',
  })

  // Checkbox state - FIXED
  const [medicalConditions, setMedicalConditions] = useState<string[]>([])
  const [familyHistory, setFamilyHistory] = useState<string[]>([])

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  // Checkbox handlers - FIXED
  const handleMedicalConditionChange = (condition: string) => {
    setMedicalConditions((prev) =>
      prev.includes(condition)
        ? prev.filter((item) => item !== condition)
        : [...prev, condition]
    )
  }

  const handleFamilyHistoryChange = (condition: string) => {
    setFamilyHistory((prev) =>
      prev.includes(condition)
        ? prev.filter((item) => item !== condition)
        : [...prev, condition]
    )
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setResult(null)

    try {
      // Validate required fields
      if (!formData.patientName || !formData.age || !formData.systolicBp || !formData.diastolicBp) {
        toast.error('Please fill in all required fields')
        setLoading(false)
        return
      }

      // Validate all numeric fields
      const requiredFields = [
        'age', 'systolicBp', 'diastolicBp', 'heartRate',
        'height', 'weight', 'glucose', 'cholesterol'
      ]

      for (const field of requiredFields) {
        if (!formData[field as keyof typeof formData] || isNaN(parseFloat(formData[field as keyof typeof formData]))) {
          toast.error(`Please enter a valid value for ${field}`)
          setLoading(false)
          return
        }
      }

      // Calculate BMI
      const heightM = parseFloat(formData.height) / 100
      const weightKg = parseFloat(formData.weight)
      const bmi = weightKg / (heightM * heightM)

      if (isNaN(bmi) || bmi < 10 || bmi > 50) {
        toast.error('Invalid height or weight values')
        setLoading(false)
        return
      }

      // Generate a local patient ID (backend /patients endpoint not available on v1)
      const patientId = `PT-${crypto.randomUUID().slice(0, 8).toUpperCase()}`
      toast.success(`Patient ID: ${patientId}`)

      // Build prediction payload for /predict endpoint
      const predictionPayload = {
        age: parseInt(formData.age),
        gender: formData.gender,
        systolic_bp: parseFloat(formData.systolicBp),
        diastolic_bp: parseFloat(formData.diastolicBp),
        heart_rate: parseFloat(formData.heartRate),
        bmi: parseFloat(bmi.toFixed(2)),
        glucose: parseFloat(formData.glucose),
        hba1c: parseFloat(formData.hba1c),
        cholesterol: parseFloat(formData.cholesterol),
        creatinine: parseFloat(formData.creatinine),
        smoking_status: formData.smokingStatus,
      }

      console.log('Sending prediction request:', predictionPayload)

      // Call the backend directly to bypass Next.js rewrites (which require a dev server restart)
      const predictionResponse = await fetch('http://localhost:8000/api/v1/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(predictionPayload),
      })

      if (!predictionResponse.ok) {
        const errorData = await predictionResponse.json().catch(() => ({}))
        console.error('Prediction error:', errorData)
        throw new Error(errorData?.detail || errorData?.detail?.message || 'Failed to get prediction')
      }

      const prediction = await predictionResponse.json()

      // Attach local patient ID and BMI to result
      prediction.patient_id = patientId
      prediction.bmi = parseFloat(bmi.toFixed(1))

      setResult(prediction)
      toast.success('Risk analysis completed!')

    } catch (error: any) {
      console.error('Error:', error)
      toast.error(error.message || 'Failed to complete assessment')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-[#070A0F] text-white p-6">
      <div className="mx-auto max-w-4xl">
        <h1 className="text-3xl font-bold mb-2">Health Risk Assessment</h1>
        <p className="text-white/70 mb-8">Complete the form below to analyze health risks</p>

        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Patient Information */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Patient Information</CardTitle>
              <CardDescription>Basic demographic information</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <Label htmlFor="patientName">Patient Name *</Label>
                  <Input
                    id="patientName"
                    name="patientName"
                    value={formData.patientName}
                    onChange={handleInputChange}
                    required
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="age">Age *</Label>
                  <Input
                    id="age"
                    name="age"
                    type="number"
                    value={formData.age}
                    onChange={handleInputChange}
                    required
                    min="1"
                    max="130"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="gender">Gender</Label>
                  <select
                    id="gender"
                    name="gender"
                    value={formData.gender}
                    onChange={handleInputChange}
                    className="w-full h-10 px-3 rounded-md bg-white/5 border border-white/10"
                  >
                    <option value="male">Male</option>
                    <option value="female">Female</option>
                    <option value="other">Other</option>
                  </select>
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Vital Signs */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Vital Signs</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <Label htmlFor="systolicBp">Systolic BP (mmHg) *</Label>
                  <Input
                    id="systolicBp"
                    name="systolicBp"
                    type="number"
                    value={formData.systolicBp}
                    onChange={handleInputChange}
                    required
                    min="60"
                    max="250"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="diastolicBp">Diastolic BP (mmHg) *</Label>
                  <Input
                    id="diastolicBp"
                    name="diastolicBp"
                    type="number"
                    value={formData.diastolicBp}
                    onChange={handleInputChange}
                    required
                    min="40"
                    max="150"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="heartRate">Heart Rate (bpm) *</Label>
                  <Input
                    id="heartRate"
                    name="heartRate"
                    type="number"
                    value={formData.heartRate}
                    onChange={handleInputChange}
                    required
                    min="30"
                    max="200"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="temperature">Temperature (°F)</Label>
                  <Input
                    id="temperature"
                    name="temperature"
                    type="number"
                    step="0.1"
                    value={formData.temperature}
                    onChange={handleInputChange}
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="respiratoryRate">Respiratory Rate</Label>
                  <Input
                    id="respiratoryRate"
                    name="respiratoryRate"
                    type="number"
                    value={formData.respiratoryRate}
                    onChange={handleInputChange}
                    className="bg-white/5 border-white/10"
                  />
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Body Measurements */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Body Measurements</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <Label htmlFor="height">Height (cm) *</Label>
                  <Input
                    id="height"
                    name="height"
                    type="number"
                    value={formData.height}
                    onChange={handleInputChange}
                    required
                    min="50"
                    max="250"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="weight">Weight (kg) *</Label>
                  <Input
                    id="weight"
                    name="weight"
                    type="number"
                    value={formData.weight}
                    onChange={handleInputChange}
                    required
                    min="20"
                    max="500"
                    className="bg-white/5 border-white/10"
                  />
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Lab Results */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Lab Results</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <Label htmlFor="glucose">Glucose (mg/dL) *</Label>
                  <Input
                    id="glucose"
                    name="glucose"
                    type="number"
                    value={formData.glucose}
                    onChange={handleInputChange}
                    required
                    min="50"
                    max="400"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="hba1c">HbA1c (%)</Label>
                  <Input
                    id="hba1c"
                    name="hba1c"
                    type="number"
                    step="0.1"
                    value={formData.hba1c}
                    onChange={handleInputChange}
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="cholesterol">Cholesterol (mg/dL) *</Label>
                  <Input
                    id="cholesterol"
                    name="cholesterol"
                    type="number"
                    value={formData.cholesterol}
                    onChange={handleInputChange}
                    required
                    min="100"
                    max="400"
                    className="bg-white/5 border-white/10"
                  />
                </div>
                <div>
                  <Label htmlFor="creatinine">Creatinine (mg/dL)</Label>
                  <Input
                    id="creatinine"
                    name="creatinine"
                    type="number"
                    step="0.1"
                    value={formData.creatinine}
                    onChange={handleInputChange}
                    className="bg-white/5 border-white/10"
                  />
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Lifestyle Factors */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Lifestyle Factors</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <Label htmlFor="smokingStatus">Smoking Status</Label>
                  <select
                    id="smokingStatus"
                    name="smokingStatus"
                    value={formData.smokingStatus}
                    onChange={handleInputChange}
                    className="w-full h-10 px-3 rounded-md bg-white/5 border border-white/10"
                  >
                    <option value="never">Never</option>
                    <option value="former">Former</option>
                    <option value="current">Current</option>
                  </select>
                </div>
                <div>
                  <Label htmlFor="alcoholConsumption">Alcohol Consumption</Label>
                  <select
                    id="alcoholConsumption"
                    name="alcoholConsumption"
                    value={formData.alcoholConsumption}
                    onChange={handleInputChange}
                    className="w-full h-10 px-3 rounded-md bg-white/5 border border-white/10"
                  >
                    <option value="none">None</option>
                    <option value="moderate">Moderate</option>
                    <option value="heavy">Heavy</option>
                  </select>
                </div>
                <div>
                  <Label htmlFor="physicalActivity">Physical Activity</Label>
                  <select
                    id="physicalActivity"
                    name="physicalActivity"
                    value={formData.physicalActivity}
                    onChange={handleInputChange}
                    className="w-full h-10 px-3 rounded-md bg-white/5 border border-white/10"
                  >
                    <option value="low">Low</option>
                    <option value="moderate">Moderate</option>
                    <option value="high">High</option>
                  </select>
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Medical Conditions - FIXED CHECKBOXES */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Medical Conditions</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {['diabetes', 'hypertension', 'heart_disease', 'kidney_disease', 'asthma', 'cancer'].map((condition) => (
                  <label key={condition} className="flex items-center space-x-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={medicalConditions.includes(condition)}
                      onChange={() => handleMedicalConditionChange(condition)}
                      className="w-4 h-4 rounded border-white/20 bg-white/5 cursor-pointer"
                    />
                    <span className="capitalize">{condition.replace('_', ' ')}</span>
                  </label>
                ))}
              </div>
            </CardContent>
          </Card>

          {/* Family History - FIXED CHECKBOXES */}
          <Card className="bg-white/5 border-white/10">
            <CardHeader>
              <CardTitle>Family History</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {['diabetes', 'heart_disease', 'hypertension', 'stroke', 'cancer', 'kidney_disease'].map((condition) => (
                  <label key={condition} className="flex items-center space-x-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={familyHistory.includes(condition)}
                      onChange={() => handleFamilyHistoryChange(condition)}
                      className="w-4 h-4 rounded border-white/20 bg-white/5 cursor-pointer"
                    />
                    <span className="capitalize">{condition.replace('_', ' ')}</span>
                  </label>
                ))}
              </div>
            </CardContent>
          </Card>

          {/* Submit Button */}
          <div className="flex gap-4">
            <Button
              type="submit"
              disabled={loading}
              className="bg-emerald-500 hover:bg-emerald-600 text-white"
            >
              {loading ? (
                <>
                  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                  Analyzing...
                </>
              ) : (
                'Analyze Risk'
              )}
            </Button>
            <Button
              type="button"
              variant="outline"
              onClick={() => router.push('/dashboard')}
              className="border-white/20"
            >
              View Dashboard
            </Button>
          </div>
        </form>

        {/* Results Display */}
        {result && (
          <Card className="mt-8 bg-emerald-500/10 border-emerald-500/20">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <CheckCircle2 className="h-5 w-5 text-emerald-500" />
                Risk Analysis Complete
              </CardTitle>
              <CardDescription className="text-lg font-semibold text-emerald-400">
                Patient ID: {result.patient_id}
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              {/* Patient ID badge */}
              <div className="p-4 rounded-lg bg-white/5 border border-emerald-500/30">
                <p className="text-sm text-white/70 mb-1">Generated Patient ID</p>
                <p className="text-2xl font-mono font-bold text-emerald-400">{result.patient_id}</p>
                <p className="text-xs text-white/60 mt-2">Save this ID for future reference</p>
              </div>

              {/* Risk scores */}
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {(['diabetes', 'heart', 'kidney'] as const).map((disease) => (
                  <div key={disease} className="rounded-lg bg-white/5 overflow-hidden">
                    <div className="p-4">
                      <h3 className="font-semibold mb-1 capitalize">
                        {disease === 'heart' ? 'Heart Disease' : disease === 'kidney' ? 'Kidney Disease' : 'Diabetes'} Risk
                      </h3>
                      <p className="text-2xl font-bold" style={{ color: result[disease].color }}>
                        {result[disease].risk_level}
                      </p>
                      <p className="text-sm text-white/70">
                        {(result[disease].probability * 100).toFixed(1)}% probability
                      </p>
                    </div>

                    {/* Explanation: Top Contributing Factors */}
                    {result[disease].top_factors && result[disease].top_factors.length > 0 && (
                      <div className="px-4 pb-4 border-t border-white/10 pt-3">
                        <p className="text-xs font-semibold text-white/50 uppercase tracking-wider mb-2">
                          Key Risk Factors
                        </p>
                        <ul className="space-y-2">
                          {result[disease].top_factors.map((factor: any, idx: number) => (
                            <li key={idx} className="flex items-start justify-between gap-2">
                              <div className="flex items-center gap-1.5 min-w-0">
                                <span
                                  className="mt-0.5 w-2 h-2 rounded-full flex-shrink-0"
                                  style={{
                                    backgroundColor:
                                      factor.impact === 'increase'
                                        ? '#ef4444'
                                        : factor.impact === 'decrease'
                                        ? '#22c55e'
                                        : '#6b7280',
                                  }}
                                />
                                <span className="text-xs text-white/80 truncate">{factor.feature}</span>
                              </div>
                              <div className="text-right flex-shrink-0">
                                <span
                                  className="text-xs font-semibold"
                                  style={{
                                    color:
                                      factor.impact === 'increase'
                                        ? '#f87171'
                                        : factor.impact === 'decrease'
                                        ? '#4ade80'
                                        : '#9ca3af',
                                  }}
                                >
                                  {factor.impact === 'increase' ? '↑ Risk' : factor.impact === 'decrease' ? '↓ Risk' : '—'}
                                </span>
                                {factor.value !== undefined && factor.value !== 'N/A' && (
                                  <p className="text-xs text-white/40">
                                    {typeof factor.value === 'number' ? factor.value.toFixed(1) : factor.value}
                                  </p>
                                )}
                              </div>
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                ))}
              </div>

              {/* Overall Risk Score */}
              <div className="p-4 rounded-lg bg-white/5">
                <h3 className="font-semibold mb-2">Overall Risk Score</h3>
                <p className="text-3xl font-bold">{result.overall_risk_score}/100</p>
              </div>

              {/* Recommendations */}
              {result.recommendations && result.recommendations.length > 0 && (
                <div className="p-4 rounded-lg bg-white/5">
                  <h3 className="font-semibold mb-3">Recommendations</h3>
                  <ul className="space-y-2">
                    {result.recommendations.map((rec: string, idx: number) => (
                      <li key={idx} className="flex items-start gap-2 text-sm text-white/80">
                        <span className="mt-1 text-emerald-400 flex-shrink-0">✓</span>
                        {rec}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}


'use client'

import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Loader2, CheckCircle2, AlertCircle } from 'lucide-react'
import { toast } from 'sonner'

export default function LabResultsPage() {
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState(false)
  
  const [formData, setFormData] = useState({
    patientId: '',
    glucose: '',
    hba1c: '',
    cholesterol: '',
    hdl: '',
    ldl: '',
    triglycerides: '',
    creatinine: '',
    notes: ''
  })

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setSuccess(false)

    try {
      // Validate required fields
      if (!formData.patientId || !formData.glucose || !formData.hba1c || !formData.cholesterol || !formData.creatinine) {
        toast.error('Please fill in all required fields')
        setLoading(false)
        return
      }

      // Prepare data for API
      const labData: any = {
        patient_id: formData.patientId,
        glucose: parseFloat(formData.glucose),
        hba1c: parseFloat(formData.hba1c),
        cholesterol: parseFloat(formData.cholesterol),
        creatinine: parseFloat(formData.creatinine),
      }

      // Add optional fields if provided
      if (formData.hdl) labData.hdl = parseFloat(formData.hdl)
      if (formData.ldl) labData.ldl = parseFloat(formData.ldl)
      if (formData.triglycerides) labData.triglycerides = parseFloat(formData.triglycerides)
      if (formData.notes) labData.notes = formData.notes

      // Send to backend
      const response = await fetch('/api/backend/lab-results', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(labData),
      })

      if (!response.ok) {
        const error = await response.json()
        throw new Error(error.error || 'Failed to save lab results')
      }

      const result = await response.json()
      
      toast.success(`Lab results saved! ID: ${result.lab_result_id}`)
      setSuccess(true)

      // Reset form
      setFormData({
        patientId: '',
        glucose: '',
        hba1c: '',
        cholesterol: '',
        hdl: '',
        ldl: '',
        triglycerides: '',
        creatinine: '',
        notes: ''
      })

    } catch (error: any) {
      console.error('Error:', error)
      toast.error(error.message || 'Failed to save lab results')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="p-6 space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Lab Results</h1>
        <p className="text-muted-foreground mt-2">Enter and save patient lab results</p>
      </div>

      {success && (
        <Card className="bg-emerald-500/10 border-emerald-500/20">
          <CardContent className="pt-6">
            <div className="flex items-center gap-2 text-emerald-400">
              <CheckCircle2 className="h-5 w-5" />
              <p className="font-semibold">Lab results saved successfully!</p>
            </div>
          </CardContent>
        </Card>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Patient ID */}
        <Card>
          <CardHeader>
            <CardTitle>Patient Information</CardTitle>
            <CardDescription>Enter the patient ID from their assessment</CardDescription>
          </CardHeader>
          <CardContent>
            <div>
              <Label htmlFor="patientId">Patient ID *</Label>
              <Input
                id="patientId"
                name="patientId"
                value={formData.patientId}
                onChange={handleInputChange}
                placeholder="PAT-XXXXXXXX"
                required
                className="font-mono"
              />
              <p className="text-xs text-muted-foreground mt-1">
                Format: PAT-XXXXXXXX (e.g., PAT-A1B2C3D4)
              </p>
            </div>
          </CardContent>
        </Card>

        {/* Blood Sugar Tests */}
        <Card>
          <CardHeader>
            <CardTitle>Blood Sugar Tests</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <Label htmlFor="glucose">Glucose (mg/dL) *</Label>
                <Input
                  id="glucose"
                  name="glucose"
                  type="number"
                  step="0.1"
                  value={formData.glucose}
                  onChange={handleInputChange}
                  required
                  min="50"
                  max="400"
                  placeholder="70-100 (normal fasting)"
                />
              </div>
              <div>
                <Label htmlFor="hba1c">HbA1c (%) *</Label>
                <Input
                  id="hba1c"
                  name="hba1c"
                  type="number"
                  step="0.1"
                  value={formData.hba1c}
                  onChange={handleInputChange}
                  required
                  min="3"
                  max="15"
                  placeholder="4.0-5.6 (normal)"
                />
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Lipid Panel */}
        <Card>
          <CardHeader>
            <CardTitle>Lipid Panel</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <Label htmlFor="cholesterol">Total Cholesterol (mg/dL) *</Label>
                <Input
                  id="cholesterol"
                  name="cholesterol"
                  type="number"
                  step="0.1"
                  value={formData.cholesterol}
                  onChange={handleInputChange}
                  required
                  min="100"
                  max="400"
                  placeholder="< 200 (desirable)"
                />
              </div>
              <div>
                <Label htmlFor="hdl">HDL Cholesterol (mg/dL)</Label>
                <Input
                  id="hdl"
                  name="hdl"
                  type="number"
                  step="0.1"
                  value={formData.hdl}
                  onChange={handleInputChange}
                  min="0"
                  max="150"
                  placeholder="> 40 (men), > 50 (women)"
                />
              </div>
              <div>
                <Label htmlFor="ldl">LDL Cholesterol (mg/dL)</Label>
                <Input
                  id="ldl"
                  name="ldl"
                  type="number"
                  step="0.1"
                  value={formData.ldl}
                  onChange={handleInputChange}
                  min="0"
                  max="500"
                  placeholder="< 100 (optimal)"
                />
              </div>
              <div>
                <Label htmlFor="triglycerides">Triglycerides (mg/dL)</Label>
                <Input
                  id="triglycerides"
                  name="triglycerides"
                  type="number"
                  step="0.1"
                  value={formData.triglycerides}
                  onChange={handleInputChange}
                  min="0"
                  max="1000"
                  placeholder="< 150 (normal)"
                />
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Kidney Function */}
        <Card>
          <CardHeader>
            <CardTitle>Kidney Function</CardTitle>
          </CardHeader>
          <CardContent>
            <div>
              <Label htmlFor="creatinine">Creatinine (mg/dL) *</Label>
              <Input
                id="creatinine"
                name="creatinine"
                type="number"
                step="0.01"
                value={formData.creatinine}
                onChange={handleInputChange}
                required
                min="0.1"
                max="10"
                placeholder="0.7-1.3 (normal)"
              />
            </div>
          </CardContent>
        </Card>

        {/* Notes */}
        <Card>
          <CardHeader>
            <CardTitle>Additional Notes</CardTitle>
          </CardHeader>
          <CardContent>
            <div>
              <Label htmlFor="notes">Notes (Optional)</Label>
              <textarea
                id="notes"
                name="notes"
                value={formData.notes}
                onChange={handleInputChange}
                rows={3}
                className="w-full px-3 py-2 rounded-md bg-white/5 border border-white/10 text-white"
                placeholder="Any additional observations or notes..."
              />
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
                Saving...
              </>
            ) : (
              'Save Lab Results'
            )}
          </Button>
          <Button
            type="button"
            variant="outline"
            onClick={() => window.history.back()}
            className="border-white/20"
          >
            Cancel
          </Button>
        </div>
      </form>
    </div>
  )
}

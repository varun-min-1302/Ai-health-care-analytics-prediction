'use client'

import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { reportGenerationSchema, ReportGenerationInput } from '@/lib/schemas'
import { DashboardCard } from '@/components/dashboard-card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Checkbox } from '@/components/ui/checkbox'
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table'
import { DownloadCloud, FileText, Trash2 } from 'lucide-react'
import { toast } from 'sonner'

const recentReports = [
  {
    id: '1',
    patientName: 'John Smith',
    date: '2024-12-15',
    type: 'Risk Assessment',
    format: 'PDF',
    size: '2.4 MB',
  },
  {
    id: '2',
    patientName: 'Sarah Johnson',
    date: '2024-12-14',
    type: 'Lab Results',
    format: 'PDF',
    size: '1.8 MB',
  },
  {
    id: '3',
    patientName: 'Michael Brown',
    date: '2024-12-13',
    type: 'Comprehensive Report',
    format: 'CSV',
    size: '0.5 MB',
  },
  {
    id: '4',
    patientName: 'Emma Wilson',
    date: '2024-12-12',
    type: 'Risk Assessment',
    format: 'PDF',
    size: '2.2 MB',
  },
  {
    id: '5',
    patientName: 'David Miller',
    date: '2024-12-11',
    type: 'Trend Analysis',
    format: 'CSV',
    size: '0.8 MB',
  },
]

export default function ReportsPage() {
  const [reports, setReports] = useState(recentReports)

  const {
    register,
    handleSubmit,
    formState: { isSubmitting, errors },
    reset,
    watch,
    setValue,
  } = useForm<ReportGenerationInput>({
    resolver: zodResolver(reportGenerationSchema),
    defaultValues: {
      format: 'pdf',
      includeCharts: true,
      includeInsights: true,
    },
  })

  const includeCharts = watch('includeCharts')
  const includeInsights = watch('includeInsights')

  const onSubmit = async (data: ReportGenerationInput) => {
    try {
      toast.info('Generating report from backend...')
      
      // Call the real backend endpoint
      const response = await fetch('/api/generate-report', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          patient_id: data.patientId,
          include_charts: includeCharts,
          include_insights: includeInsights
        })
      })
      
      if (!response.ok) {
        throw new Error('Failed to generate report')
      }
        
      const result = await response.json()
      
      // Create a downloadable file from the backend's report data
      const jsonStr = JSON.stringify(result.report_data, null, 2)
      const blob = new Blob([jsonStr], { type: 'application/json' })
      const url = URL.createObjectURL(blob)
      
      // Trigger browser download
      const a = document.createElement('a')
      a.href = url
      // Use the chosen format or default to json
      a.download = `report_${data.patientId}.${data.format === 'csv' ? 'csv' : 'json'}`
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
      
      toast.success('Report generated and downloaded successfully!')
      reset()
    } catch (error) {
      console.error(error)
      toast.error('Failed to generate report. Make sure the Patient ID is valid.')
    }
  }

  const handleDeleteReport = (id: string) => {
    setReports(reports.filter((r) => r.id !== id))
    toast.success('Report deleted')
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold">Reports</h1>
        <p className="text-muted-foreground mt-2">Generate and manage patient reports</p>
      </div>

      {/* Report Generation Form */}
      <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
        <DashboardCard title="Generate New Report" description="Create a custom patient report">
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <Label htmlFor="patientId">Patient ID *</Label>
                <Input
                  id="patientId"
                  placeholder="Enter patient ID"
                  {...register('patientId')}
                />
                {errors.patientId && (
                  <span className="text-sm text-destructive">{errors.patientId.message}</span>
                )}
              </div>

              <div className="space-y-2">
                <Label htmlFor="format">Report Format *</Label>
                <select
                  id="format"
                  className="w-full px-3 py-2 border border-input rounded-md bg-background text-foreground"
                  {...register('format')}
                >
                  <option value="pdf">PDF Document</option>
                  <option value="csv">CSV Data</option>
                </select>
                {errors.format && (
                  <span className="text-sm text-destructive">{errors.format.message}</span>
                )}
              </div>
            </div>

            <div className="space-y-4 p-5 bg-white/5 border border-white/10 rounded-xl">
              <Label className="text-base font-semibold text-white/90">Report Options</Label>

              <div className="flex flex-wrap gap-4">
                <button
                  type="button"
                  onClick={() => setValue('includeCharts', !includeCharts, { shouldDirty: true })}
                  className={`px-4 py-2.5 rounded-full text-sm font-medium transition-all duration-200 border flex items-center gap-3 shadow-sm ${
                    includeCharts 
                      ? 'bg-blue-500/10 border-blue-500/50 text-blue-400 ring-1 ring-blue-500/50' 
                      : 'bg-[#0f172a] border-white/10 text-muted-foreground hover:bg-white/10 hover:border-white/30'
                  }`}
                >
                  <div className={`w-3.5 h-3.5 rounded-full border transition-colors ${includeCharts ? 'bg-blue-500 border-blue-500' : 'bg-black/20 border-white/20'}`} />
                  Include Charts & Visualizations
                </button>

                <button
                  type="button"
                  onClick={() => setValue('includeInsights', !includeInsights, { shouldDirty: true })}
                  className={`px-4 py-2.5 rounded-full text-sm font-medium transition-all duration-200 border flex items-center gap-3 shadow-sm ${
                    includeInsights 
                      ? 'bg-purple-500/10 border-purple-500/50 text-purple-400 ring-1 ring-purple-500/50' 
                      : 'bg-[#0f172a] border-white/10 text-muted-foreground hover:bg-white/10 hover:border-white/30'
                  }`}
                >
                  <div className={`w-3.5 h-3.5 rounded-full border transition-colors ${includeInsights ? 'bg-purple-500 border-purple-500' : 'bg-black/20 border-white/20'}`} />
                  Include Clinical Insights & Recommendations
                </button>
              </div>
            </div>

            <div className="flex gap-4">
              <Button type="submit" size="lg" disabled={isSubmitting} className="gap-2">
                <DownloadCloud className="w-4 h-4" />
                {isSubmitting ? 'Generating...' : 'Generate Report'}
              </Button>
              <Button type="button" variant="outline" size="lg" onClick={() => reset()}>
                Clear
              </Button>
            </div>
          </div>
        </DashboardCard>
      </form>

      {/* Report Templates Info */}
      <DashboardCard
        title="Report Templates"
        description="Available report types"
        className="bg-blue-50 dark:bg-blue-950/20"
      >
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h4 className="font-semibold mb-3">Risk Assessment Report</h4>
            <p className="text-sm text-muted-foreground mb-3">
              Comprehensive risk analysis including disease probabilities, risk factors, and recommendations.
            </p>
            <ul className="text-sm space-y-1 text-muted-foreground">
              <li>• Overall risk score</li>
              <li>• Disease-specific risks</li>
              <li>• Key risk factors</li>
              <li>• Clinical recommendations</li>
            </ul>
          </div>
          <div>
            <h4 className="font-semibold mb-3">Comprehensive Health Report</h4>
            <p className="text-sm text-muted-foreground mb-3">
              Complete patient health profile with vitals, labs, trends, and full analysis.
            </p>
            <ul className="text-sm space-y-1 text-muted-foreground">
              <li>• Patient demographics</li>
              <li>• Lab results summary</li>
              <li>• Health trends</li>
              <li>• Follow-up recommendations</li>
            </ul>
          </div>
        </div>
      </DashboardCard>

      {/* Recent Reports Table */}
      <DashboardCard
        title="Recent Reports"
        description="Previously generated reports"
        headerAction={
          <Button variant="outline" size="sm">View All</Button>
        }
      >
        <div className="overflow-x-auto">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Patient</TableHead>
                <TableHead>Date</TableHead>
                <TableHead>Type</TableHead>
                <TableHead>Format</TableHead>
                <TableHead>Size</TableHead>
                <TableHead className="text-right">Actions</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {reports.map((report) => (
                <TableRow key={report.id}>
                  <TableCell className="font-medium">{report.patientName}</TableCell>
                  <TableCell>{report.date}</TableCell>
                  <TableCell>{report.type}</TableCell>
                  <TableCell>
                    <span className="inline-flex items-center gap-1 px-2 py-1 rounded bg-muted text-sm">
                      <FileText className="w-3 h-3" />
                      {report.format}
                    </span>
                  </TableCell>
                  <TableCell>{report.size}</TableCell>
                  <TableCell className="text-right space-x-2">
                    <Button variant="ghost" size="sm" className="gap-1">
                      <DownloadCloud className="w-4 h-4" />
                      Download
                    </Button>
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => handleDeleteReport(report.id)}
                      className="gap-1 text-destructive hover:text-destructive"
                    >
                      <Trash2 className="w-4 h-4" />
                    </Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </div>
      </DashboardCard>

      {/* Export Instructions */}
      <DashboardCard
        title="Bulk Export"
        description="Export multiple reports at once"
        className="bg-muted/50"
      >
        <div className="space-y-4">
          <p className="text-sm text-muted-foreground">
            You can export all reports from a specific date range or for specific departments.
          </p>
          <div className="flex gap-4">
            <Button variant="outline" size="lg">
              Export All Reports
            </Button>
            <Button variant="outline" size="lg">
              Export by Date Range
            </Button>
            <Button variant="outline" size="lg">
              Export by Department
            </Button>
          </div>
        </div>
      </DashboardCard>
    </div>
  )
}

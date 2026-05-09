'use client'

import { useState, useEffect } from 'react'
import { DashboardCard } from '@/components/dashboard-card'
import { StatsCard } from '@/components/stats-card'
import { RiskBadge } from '@/components/risk-badge'
import { Button } from '@/components/ui/button'
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table'
import {
  EMPTY_ANALYTICS_DATA,
  extractAnalyticsMessage,
  normalizeAnalyticsData,
  type AnalyticsData,
} from '@/lib/analytics'
import { Users, AlertCircle, Activity, Loader2 } from 'lucide-react'
import { toast } from 'sonner'

export default function DashboardPage() {
  const [analytics, setAnalytics] = useState<AnalyticsData>(EMPTY_ANALYTICS_DATA)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchAnalytics()
  }, [])

  const fetchAnalytics = async () => {
    try {
      const response = await fetch('/api/backend/analytics')
      const payload = await response.json().catch(() => null)

      if (!response.ok) {
        throw new Error(extractAnalyticsMessage(payload, 'Failed to fetch analytics'))
      }

      setAnalytics(normalizeAnalyticsData(payload))
    } catch (error) {
      const message =
        error instanceof Error && error.message.trim()
          ? error.message
          : 'Failed to load dashboard data'

      toast.error(message)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <Loader2 className="w-8 h-8 animate-spin" />
      </div>
    )
  }

  const stats = analytics

  const highRiskCount = stats.risk_distribution['High'] || 0
  const mediumRiskCount = stats.risk_distribution['Medium'] || 0
  const lowRiskCount = stats.risk_distribution['Low'] || 0

  return (
    <div className="p-6 space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">Dashboard</h1>
        <Button onClick={fetchAnalytics} variant="outline" size="sm">
          Refresh
        </Button>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatsCard
          label="Total Patients"
          value={stats.total_patients.toLocaleString()}
          icon={<Users className="w-5 h-5" />}
          variant="default"
        />
        <StatsCard
          label="Total Assessments"
          value={stats.total_assessments.toLocaleString()}
          icon={<Activity className="w-5 h-5" />}
          variant="success"
        />
        <StatsCard
          label="High Risk Patients"
          value={highRiskCount.toString()}
          icon={<AlertCircle className="w-5 h-5" />}
          variant="destructive"
        />
        <StatsCard
          label="Avg Risk Score"
          value={stats.average_risk_score.toString()}
          icon={<Activity className="w-5 h-5" />}
          variant="warning"
        />
      </div>

      {/* Risk Distribution */}
      <DashboardCard title="Risk Distribution" description="Patient risk level breakdown">
        <div className="grid grid-cols-3 gap-4">
          <div className="p-4 bg-green-500/20 rounded-lg text-center">
            <div className="text-2xl font-bold text-green-400">{lowRiskCount}</div>
            <div className="text-sm text-muted-foreground">Low Risk</div>
          </div>
          <div className="p-4 bg-yellow-500/20 rounded-lg text-center">
            <div className="text-2xl font-bold text-yellow-400">{mediumRiskCount}</div>
            <div className="text-sm text-muted-foreground">Medium Risk</div>
          </div>
          <div className="p-4 bg-red-500/20 rounded-lg text-center">
            <div className="text-2xl font-bold text-red-400">{highRiskCount}</div>
            <div className="text-sm text-muted-foreground">High Risk</div>
          </div>
        </div>
      </DashboardCard>

      {/* Recent Assessments */}
      <DashboardCard 
        title="Recent Patient Assessments" 
        description="Latest submitted assessments"
        headerAction={
          <Button variant="outline" size="sm" className="whitespace-nowrap">View All</Button>
        }
      >
        <div className="overflow-x-auto">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Patient Name</TableHead>
                <TableHead>Date</TableHead>
                <TableHead>Risk Score</TableHead>
                <TableHead>Diabetes Risk</TableHead>
                <TableHead>Heart Risk</TableHead>
                <TableHead>Kidney Risk</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {stats.recent_assessments.length > 0 ? (
                stats.recent_assessments.map((assessment: any) => (
                  <TableRow key={assessment.id} className="hover:bg-muted/50">
                    <TableCell className="font-medium">{assessment.patient_name}</TableCell>
                    <TableCell className="text-muted-foreground">
                      {new Date(assessment.created_at).toLocaleDateString()}
                    </TableCell>
                    <TableCell>
                      <span className="font-semibold">{assessment.overall_risk_score}</span>
                    </TableCell>
                    <TableCell>
                      <RiskBadge level={assessment.diabetes_risk_level?.toLowerCase() || 'low'} />
                    </TableCell>
                    <TableCell>
                      <RiskBadge level={assessment.heart_risk_level?.toLowerCase() || 'low'} />
                    </TableCell>
                    <TableCell>
                      <RiskBadge level={assessment.kidney_risk_level?.toLowerCase() || 'low'} />
                    </TableCell>
                  </TableRow>
                ))
              ) : (
                <TableRow>
                  <TableCell colSpan={6} className="text-center text-muted-foreground py-8">
                    No assessments yet. Create your first assessment!
                  </TableCell>
                </TableRow>
              )}
            </TableBody>
          </Table>
        </div>
      </DashboardCard>
    </div>
  )
}

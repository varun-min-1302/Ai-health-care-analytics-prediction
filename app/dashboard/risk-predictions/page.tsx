'use client'

import { memo } from 'react'
import { BarChart, Bar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar, ResponsiveContainer, XAxis, YAxis, CartesianGrid, Tooltip } from 'recharts'
import { DashboardCard } from '@/components/dashboard-card'
import { RiskBadge } from '@/components/risk-badge'
import { Button } from '@/components/ui/button'
import { AlertCircle, TrendingUp, Info } from 'lucide-react'
import { LazyChart } from '@/components/lazy-chart'

// Mock data for risk predictions
const riskScore = 68
const riskLevel = 'high' as const

const diseaseRisks = [
  { disease: 'Diabetes', probability: 42 },
  { disease: 'Hypertension', probability: 58 },
  { disease: 'Heart Disease', probability: 35 },
  { disease: 'Stroke', probability: 28 },
  { disease: 'Kidney Disease', probability: 22 },
]

const featureImportance = [
  { feature: 'Age', importance: 85 },
  { feature: 'BMI', importance: 78 },
  { feature: 'Blood Pressure', importance: 92 },
  { feature: 'Glucose', importance: 88 },
  { feature: 'Cholesterol', importance: 65 },
]

const recommendations = [
  {
    icon: AlertCircle,
    title: 'Immediate Actions',
    items: [
      'Schedule follow-up with cardiologist',
      'Monitor blood pressure daily',
      'Reduce sodium intake',
    ],
  },
  {
    icon: TrendingUp,
    title: 'Long-term Management',
    items: [
      'Implement exercise routine (150 min/week)',
      'Weight management program',
      'Medication review and adjustment',
    ],
  },
  {
    icon: Info,
    title: 'Monitoring',
    items: [
      'Quarterly lab work',
      'Monthly BP checks',
      'Annual comprehensive assessment',
    ],
  },
]

const getRiskColor = (risk: number) => {
  if (risk >= 60) return '#EF4444'
  if (risk >= 40) return '#F59E0B'
  return '#10B981'
}

const DiseaseRiskChart = memo(function DiseaseRiskChart() {
  return (
    <LazyChart
      title="Disease Risk Probabilities"
      description="Estimated probability for each disease condition"
    >
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={diseaseRisks}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="disease" angle={-45} textAnchor="end" height={80} />
          <YAxis />
          <Tooltip />
          <Bar dataKey="probability" fill="#3B82F6" radius={[8, 8, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </LazyChart>
  )
})

const FeatureImportanceChart = memo(function FeatureImportanceChart() {
  return (
    <LazyChart
      title="Feature Importance"
      description="Key factors influencing risk assessment"
    >
      <ResponsiveContainer width="100%" height={300}>
        <RadarChart data={featureImportance}>
          <PolarGrid />
          <PolarAngleAxis dataKey="feature" />
          <PolarRadiusAxis />
          <Radar
            name="Importance"
            dataKey="importance"
            stroke="#3B82F6"
            fill="#3B82F6"
            fillOpacity={0.6}
          />
          <Tooltip />
        </RadarChart>
      </ResponsiveContainer>
    </LazyChart>
  )
})

export default function RiskPredictionsPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold">Risk Predictions</h1>
        <p className="text-muted-foreground mt-2">AI-powered disease risk assessment and analysis</p>
      </div>

      {/* Overall Risk Score */}
      <DashboardCard title="Overall Health Risk Assessment" description="Combined risk prediction from AI model">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 items-center">
          <div className="flex flex-col items-center">
            <div className="relative w-48 h-48 flex items-center justify-center">
              <svg className="w-48 h-48 -rotate-90">
                <circle
                  cx="96"
                  cy="96"
                  r="90"
                  fill="none"
                  stroke="#e5e7eb"
                  strokeWidth="8"
                />
                <circle
                  cx="96"
                  cy="96"
                  r="90"
                  fill="none"
                  stroke={getRiskColor(riskScore)}
                  strokeWidth="8"
                  strokeDasharray={`${(riskScore / 100) * 565} 565`}
                  strokeLinecap="round"
                />
              </svg>
              <div className="absolute text-center">
                <div className="text-4xl font-bold">{riskScore}</div>
                <div className="text-sm text-muted-foreground">Risk Score</div>
              </div>
            </div>
            <div className="mt-4">
              <RiskBadge level={riskLevel} />
            </div>
          </div>

          <div className="space-y-4">
            <p className="text-lg font-semibold">Assessment Summary</p>
            <div className="space-y-3 text-sm">
              <div>
                <p className="text-muted-foreground">Model Confidence</p>
                <p className="text-lg font-semibold">94.2%</p>
              </div>
              <div>
                <p className="text-muted-foreground">Primary Risk Factor</p>
                <p className="text-lg font-semibold">Hypertension</p>
              </div>
              <div>
                <p className="text-muted-foreground">Assessment Date</p>
                <p className="text-lg font-semibold">December 15, 2024</p>
              </div>
              <div>
                <p className="text-muted-foreground">Next Review</p>
                <p className="text-lg font-semibold">January 15, 2025</p>
              </div>
            </div>
          </div>
        </div>
      </DashboardCard>

      {/* Disease Risk Probabilities */}
      <DiseaseRiskChart />

      {/* Feature Importance and Explainability */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <FeatureImportanceChart />

        <DashboardCard
          title="Model Explainability"
          description="Understanding the prediction logic"
          className="bg-blue-50 dark:bg-blue-950/20"
        >
          <div className="space-y-4">
            <p className="text-sm">
              This prediction is based on advanced machine learning algorithms trained on over 500,000 patient records.
            </p>
            <div className="space-y-3">
              <div>
                <p className="font-semibold text-sm">Top Contributing Factors</p>
                <ul className="text-sm text-muted-foreground space-y-1 mt-2">
                  <li>1. Blood Pressure (92% importance)</li>
                  <li>2. Age (85% importance)</li>
                  <li>3. Glucose Level (88% importance)</li>
                </ul>
              </div>
              <p className="text-xs text-muted-foreground">
                These factors have the strongest influence on the risk score calculation.
              </p>
            </div>
          </div>
        </DashboardCard>
      </div>

      {/* Recommendations */}
      <div>
        <h2 className="text-2xl font-bold mb-4">Clinical Recommendations</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {recommendations.map((section, idx) => {
            const Icon = section.icon
            return (
              <DashboardCard
                key={idx}
                title={section.title}
                className="border-l-4 border-l-primary"
              >
                <ul className="space-y-3">
                  {section.items.map((item, i) => (
                    <li key={i} className="flex gap-3 text-sm">
                      <span className="text-primary font-bold flex-shrink-0">•</span>
                      <span>{item}</span>
                    </li>
                  ))}
                </ul>
              </DashboardCard>
            )
          })}
        </div>
      </div>

      {/* Actions */}
      <div className="flex gap-4">
        <Button size="lg">Generate Report</Button>
        <Button size="lg" variant="outline">Share with Provider</Button>
        <Button size="lg" variant="outline">Schedule Follow-up</Button>
      </div>
    </div>
  )
}

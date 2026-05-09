'use client'

import { memo, Suspense } from 'react'
import {
  BarChart,
  Bar,
  LineChart,
  Line,
  PieChart,
  Pie,
  Cell,
  ResponsiveContainer,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
} from 'recharts'
import { DashboardCard } from '@/components/dashboard-card'
import { DashboardCardSkeleton } from '@/components/skeletons'
import { useIntersectionObserver } from '@/hooks/use-intersection-observer'
import {
  riskDistribution,
  diseaseRisks,
  trendData,
} from '@/lib/mock-data'

const RiskDistributionChart = memo(function RiskDistributionChart() {
  return (
    <DashboardCard title="Risk Distribution" description="Percentage of patients by risk level">
      <div className="w-full h-[300px]">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={riskDistribution}
              cx="50%"
              cy="50%"
              innerRadius={60}
              outerRadius={100}
              paddingAngle={2}
              dataKey="value"
            >
              {riskDistribution.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.fill} />
              ))}
            </Pie>
            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </DashboardCard>
  )
})

const DiseaseRisksChart = memo(function DiseaseRisksChart() {
  return (
    <DashboardCard title="Disease Risk Probabilities" description="Average risk percentage by disease">
      <div className="w-full h-[300px]">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={diseaseRisks}>
            <CartesianGrid strokeDasharray="3 3" opacity={0.3} />
            <XAxis 
              dataKey="name" 
              angle={-45} 
              textAnchor="end" 
              height={80}
              fontSize={12}
            />
            <YAxis fontSize={12} />
            <Tooltip />
            <Bar dataKey="probability" fill="#3B82F6" radius={[8, 8, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </DashboardCard>
  )
})

const RiskTrendsChart = memo(function RiskTrendsChart() {
  return (
    <DashboardCard
      title="Risk Trends"
      description="Average risk score over time"
      className="lg:col-span-2"
    >
      <div className="w-full h-[300px]">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={trendData}>
            <CartesianGrid strokeDasharray="3 3" opacity={0.3} />
            <XAxis dataKey="month" fontSize={12} />
            <YAxis 
              yAxisId="left" 
              label={{ value: 'Risk Score', angle: -90, position: 'insideLeft', fontSize: 12 }}
              fontSize={12}
            />
            <YAxis
              yAxisId="right"
              orientation="right"
              label={{ value: 'Assessments', angle: 90, position: 'insideRight', fontSize: 12 }}
              fontSize={12}
            />
            <Tooltip />
            <Legend />
            <Line
              yAxisId="left"
              type="monotone"
              dataKey="riskScore"
              stroke="#3B82F6"
              strokeWidth={2}
              dot={{ fill: '#3B82F6', r: 4 }}
              name="Risk Score"
            />
            <Line
              yAxisId="right"
              type="monotone"
              dataKey="assessments"
              stroke="#10B981"
              strokeWidth={2}
              dot={{ fill: '#10B981', r: 4 }}
              name="Assessments"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </DashboardCard>
  )
})

function ChartsSectionInner() {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6">
      <RiskDistributionChart />
      <DiseaseRisksChart />
      <RiskTrendsChart />
    </div>
  )
}

export default function ChartsSection() {
  const { ref, isVisible } = useIntersectionObserver()

  return (
    <div ref={ref} className="min-h-[400px]">
      {isVisible ? (
        <Suspense
          fallback={
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6">
              <DashboardCardSkeleton />
              <DashboardCardSkeleton />
              <DashboardCardSkeleton />
            </div>
          }
        >
          <ChartsSectionInner />
        </Suspense>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6">
          <DashboardCardSkeleton />
          <DashboardCardSkeleton />
          <DashboardCardSkeleton />
        </div>
      )}
    </div>
  )
}


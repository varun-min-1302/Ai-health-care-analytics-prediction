'use client'

import { Suspense } from 'react'
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, AreaChart, Area, ResponsiveContainer, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts'
import { DashboardCard } from '@/components/dashboard-card'
import { StatsCard } from '@/components/stats-card'
import { Users, TrendingUp, Activity, Heart } from 'lucide-react'
import { trendData, departmentStats, modelMetrics } from '@/lib/mock-data'
import { LazyChart } from '@/components/lazy-chart'
import { VirtualTable } from '@/components/virtual-table'
import { ChartGridSkeleton, TableSkeleton, StatsGridSkeleton } from '@/components/skeletons'

const patientDemographics = [
  { range: '18-30', value: 234 },
  { range: '31-45', value: 456 },
  { range: '46-60', value: 678 },
  { range: '60+', value: 498 },
]

const healthMetricsDistribution = [
  { metric: 'Normal BP', count: 1200, fill: '#10B981' },
  { metric: 'Elevated', count: 680, fill: '#F59E0B' },
  { metric: 'High', count: 263, fill: '#EF4444' },
]

const comparisonData = [
  { month: 'Jan', target: 80, actual: 76 },
  { month: 'Feb', target: 85, actual: 82 },
  { month: 'Mar', target: 85, actual: 88 },
  { month: 'Apr', target: 90, actual: 92 },
  { month: 'May', target: 90, actual: 94 },
  { month: 'Jun', target: 92, actual: 94 },
]

export default function AnalyticsPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold">Analytics & Insights</h1>
        <p className="text-muted-foreground mt-2">Comprehensive healthcare analytics and performance metrics</p>
      </div>

      {/* Key Metrics */}
      <Suspense fallback={<StatsGridSkeleton />}>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatsCard
            label="Total Assessments"
            value="2,867"
            icon={<Activity className="w-5 h-5" />}
            variant="default"
          />
          <StatsCard
            label="Average Risk Score"
            value="34.2"
            icon={<TrendingUp className="w-5 h-5" />}
            variant="warning"
          />
          <StatsCard
            label="Model Accuracy"
            value="94.2%"
            icon={<Activity className="w-5 h-5" />}
            variant="success"
          />
          <StatsCard
            label="Active Patients"
            value="2,543"
            icon={<Users className="w-5 h-5" />}
            variant="default"
          />
        </div>
      </Suspense>

      {/* Charts */}
      <Suspense fallback={<ChartGridSkeleton />}>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <LazyChart title="Risk Assessment Trends" description="Monthly average risk scores">
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={trendData}>
                <defs>
                  <linearGradient id="colorRisk" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#3B82F6" stopOpacity={0.8} />
                    <stop offset="95%" stopColor="#3B82F6" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis />
                <Tooltip />
                <Area type="monotone" dataKey="riskScore" stroke="#3B82F6" fillOpacity={1} fill="url(#colorRisk)" />
              </AreaChart>
            </ResponsiveContainer>
          </LazyChart>

          <LazyChart title="Assessment Volume" description="Number of assessments per month">
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={trendData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="assessments" fill="#10B981" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </LazyChart>

          <LazyChart title="Patient Demographics" description="Distribution by age group">
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={patientDemographics}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ range, value }) => `${range}: ${value}`}
                  outerRadius={80}
                  fill="#3B82F6"
                  dataKey="value"
                >
                  {patientDemographics.map((entry, index) => (
                    <Cell
                      key={`cell-${index}`}
                      fill={['#3B82F6', '#65A30D', '#EF4444', '#F59E0B'][index % 4]}
                    />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </LazyChart>

          <LazyChart title="Blood Pressure Status" description="Patient distribution by BP category">
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={healthMetricsDistribution}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="metric" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="count" radius={[8, 8, 0, 0]}>
                  {healthMetricsDistribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.fill} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </LazyChart>
        </div>
      </Suspense>

      {/* Model Performance Comparison */}
      <LazyChart
        title="Model Performance Trend"
        description="Accuracy improvement over time"
        className="lg:col-span-2"
      >
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={comparisonData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="month" />
            <YAxis yAxisId="left" />
            <Tooltip />
            <Legend />
            <Line
              yAxisId="left"
              type="monotone"
              dataKey="target"
              stroke="#3B82F6"
              strokeWidth={2}
              dot={{ fill: '#3B82F6' }}
              name="Target Accuracy"
            />
            <Line
              yAxisId="left"
              type="monotone"
              dataKey="actual"
              stroke="#10B981"
              strokeWidth={2}
              dot={{ fill: '#10B981' }}
              name="Actual Accuracy"
            />
          </LineChart>
        </ResponsiveContainer>
      </LazyChart>

      {/* Department Performance */}
      <div>
        <h2 className="text-2xl font-bold mb-4">Department Performance</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {departmentStats.map((dept, idx) => (
            <DashboardCard key={idx} title={dept.name}>
              <div className="space-y-4">
                <div>
                  <p className="text-sm text-muted-foreground">Active Patients</p>
                  <p className="text-2xl font-bold">{dept.patients}</p>
                </div>
                <div>
                  <p className="text-sm text-muted-foreground">Avg Risk Score</p>
                  <p className="text-2xl font-bold">{dept.riskAvg}</p>
                </div>
              </div>
            </DashboardCard>
          ))}
        </div>
      </div>

      {/* Model Metrics Table */}
      <Suspense fallback={<TableSkeleton />}>
        <VirtualTable
          title="Model Performance Metrics"
          description="Current AI model evaluation results"
          data={modelMetrics}
          columns={[
            { key: 'metric', label: 'Metric' },
            {
              key: 'value',
              label: 'Score',
              render: (value: number) => <span className="text-lg font-bold">{value}%</span>,
            },
            {
              key: 'value',
              label: 'Interpretation',
              render: (value: number) => (
                <span className="text-muted-foreground">
                  {value > 92 ? '✓ Excellent' : value > 85 ? '✓ Good' : '✓ Fair'}
                </span>
              ),
            },
          ]}
          pageSize={10}
        />
      </Suspense>
    </div>
  )
}

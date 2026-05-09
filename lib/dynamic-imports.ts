import dynamic from 'next/dynamic'
import { DashboardCardSkeleton } from '@/components/skeletons'

// Dynamically import large chart pages with suspense
export const AnalyticsPageDynamic = dynamic(
  () => import('@/app/dashboard/analytics/page'),
  {
    loading: () => (
      <div className="space-y-6">
        <DashboardCardSkeleton />
        <DashboardCardSkeleton />
        <DashboardCardSkeleton />
      </div>
    ),
    ssr: true,
  }
)

export const RiskPredictionsPageDynamic = dynamic(
  () => import('@/app/dashboard/risk-predictions/page'),
  {
    loading: () => (
      <div className="space-y-6">
        <DashboardCardSkeleton />
        <DashboardCardSkeleton />
      </div>
    ),
    ssr: true,
  }
)

export const ReportsPageDynamic = dynamic(
  () => import('@/app/dashboard/reports/page'),
  {
    loading: () => (
      <div className="space-y-6">
        <DashboardCardSkeleton />
        <DashboardCardSkeleton />
      </div>
    ),
    ssr: true,
  }
)

import { Skeleton } from '@/components/ui/skeleton'
import { DashboardCard } from '@/components/dashboard-card'

export function DashboardCardSkeleton() {
  return (
    <DashboardCard title="" description="">
      <div className="space-y-3">
        <Skeleton className="h-[300px] w-full" />
      </div>
    </DashboardCard>
  )
}

export function StatsCardSkeleton() {
  return (
    <div className="p-6 rounded-lg border border-border bg-card">
      <Skeleton className="h-4 w-20 mb-2" />
      <Skeleton className="h-8 w-16 mb-4" />
      <Skeleton className="h-5 w-5" />
    </div>
  )
}

export function StatsGridSkeleton() {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {Array.from({ length: 6 }).map((_, i) => (
        <StatsCardSkeleton key={i} />
      ))}
    </div>
  )
}

export function ChartGridSkeleton() {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <DashboardCardSkeleton />
      <DashboardCardSkeleton />
      <DashboardCardSkeleton />
    </div>
  )
}

export function TableSkeleton() {
  return (
    <DashboardCard title="" description="">
      <div className="space-y-3">
        {Array.from({ length: 5 }).map((_, i) => (
          <Skeleton key={i} className="h-12 w-full" />
        ))}
      </div>
    </DashboardCard>
  )
}

export function FormSkeleton() {
  return (
    <DashboardCard title="" description="">
      <div className="space-y-4">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i}>
            <Skeleton className="h-4 w-24 mb-2" />
            <Skeleton className="h-10 w-full" />
          </div>
        ))}
      </div>
    </DashboardCard>
  )
}

'use client'

import { ReactNode, memo } from 'react'
import { useIntersectionObserver } from '@/hooks/use-intersection-observer'
import { DashboardCard } from '@/components/dashboard-card'
import { Skeleton } from '@/components/ui/skeleton'

interface LazyChartProps {
  title: string
  description?: string
  children: ReactNode
  className?: string
  headerAction?: ReactNode
}

export const LazyChart = memo(function LazyChart({
  title,
  description,
  children,
  className,
  headerAction,
}: LazyChartProps) {
  const { ref, isVisible } = useIntersectionObserver({ threshold: 0.1 })

  return (
    <div ref={ref}>
      {isVisible ? (
        <DashboardCard
          title={title}
          description={description}
          className={className}
          headerAction={headerAction}
        >
          {children}
        </DashboardCard>
      ) : (
        <div className={className}>
          <div className="rounded-lg border border-border bg-card p-6">
            <Skeleton className="h-[300px] w-full" />
          </div>
        </div>
      )}
    </div>
  )
})

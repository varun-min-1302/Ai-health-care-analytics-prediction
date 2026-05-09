import { ReactNode, memo } from 'react'
import { Card } from '@/components/ui/card'
import { cn } from '@/lib/utils'

interface StatsCardProps {
  label: string
  value: string | number
  icon?: ReactNode
  variant?: 'default' | 'success' | 'warning' | 'destructive'
  trend?: string
  className?: string
}

const variantClasses = {
  default: 'bg-blue-50 dark:bg-blue-950/20 text-blue-900 dark:text-blue-100',
  success: 'bg-green-50 dark:bg-green-950/20 text-green-900 dark:text-green-100',
  warning: 'bg-yellow-50 dark:bg-yellow-950/20 text-yellow-900 dark:text-yellow-100',
  destructive: 'bg-red-50 dark:bg-red-950/20 text-red-900 dark:text-red-100',
}

export const StatsCard = memo(function StatsCard({
  label,
  value,
  icon,
  variant = 'default',
  trend,
  className,
}: StatsCardProps) {
  return (
    <Card className={cn('p-6 transition-all duration-200 hover:shadow-md', variantClasses[variant], className)}>
      <div className="flex items-start justify-between">
        <div className="min-w-0 flex-1">
          <p className="text-sm font-medium opacity-75 truncate">{label}</p>
          <p className="text-2xl font-bold mt-2 tabular-nums">{value}</p>
          {trend && <p className="text-xs mt-1 text-muted-foreground">{trend}</p>}
        </div>
        {icon && <div className="flex-shrink-0 ml-2">{icon}</div>}
      </div>
    </Card>
  )
})

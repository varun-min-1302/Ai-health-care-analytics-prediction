import { Badge } from '@/components/ui/badge'
import { cn } from '@/lib/utils'

interface RiskBadgeProps {
  level: 'low' | 'medium' | 'high'
  className?: string
}

export function RiskBadge({ level, className }: RiskBadgeProps) {
  const variants = {
    low: 'bg-green-100 text-green-800 dark:bg-green-950 dark:text-green-200',
    medium: 'bg-yellow-100 text-yellow-800 dark:bg-yellow-950 dark:text-yellow-200',
    high: 'bg-red-100 text-red-800 dark:bg-red-950 dark:text-red-200',
  }

  const labels = {
    low: 'Low Risk',
    medium: 'Medium Risk',
    high: 'High Risk',
  }

  return (
    <Badge className={cn(variants[level], className)}>
      {labels[level]}
    </Badge>
  )
}

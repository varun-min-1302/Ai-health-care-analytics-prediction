import { ReactNode, memo } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { cn } from '@/lib/utils'

interface DashboardCardProps {
  title: string
  description?: string
  children: ReactNode
  className?: string
  headerAction?: ReactNode
}

export const DashboardCard = memo(function DashboardCard({
  title,
  description,
  children,
  className,
  headerAction,
}: DashboardCardProps) {
  return (
    <Card className={cn('transition-all duration-200 hover:shadow-md', className)}>
      <CardHeader className="flex flex-row items-center justify-between pb-3 space-y-0">
        <div className="space-y-1 min-w-0 flex-1">
          <CardTitle className="text-lg truncate">{title}</CardTitle>
          {description && <CardDescription className="text-sm">{description}</CardDescription>}
        </div>
        {headerAction && <div className="flex-shrink-0 ml-2">{headerAction}</div>}
      </CardHeader>
      <CardContent>{children}</CardContent>
    </Card>
  )
})

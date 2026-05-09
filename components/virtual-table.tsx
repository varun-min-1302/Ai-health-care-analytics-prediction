'use client'

import { memo, useMemo } from 'react'
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table'
import { DashboardCard } from '@/components/dashboard-card'
import { ReactNode } from 'react'

interface VirtualTableProps<T extends Record<string, any>> {
  title: string
  description?: string
  columns: {
    key: keyof T
    label: string
    render?: (value: any, row: T) => ReactNode
  }[]
  data: T[]
  headerAction?: ReactNode
  pageSize?: number
}

export const VirtualTable = memo(function VirtualTable<T extends Record<string, any>>({
  title,
  description,
  columns,
  data,
  headerAction,
  pageSize = 10,
}: VirtualTableProps<T>) {
  // Memoize paginated data to prevent unnecessary re-renders
  const paginatedData = useMemo(() => {
    return data.slice(0, pageSize)
  }, [data, pageSize])

  return (
    <DashboardCard
      title={title}
      description={description}
      headerAction={headerAction}
    >
      <div className="overflow-x-auto">
        <Table>
          <TableHeader>
            <TableRow>
              {columns.map((col, colIdx) => (
                <TableHead key={`header-${colIdx}`}>
                  {col.label}
                </TableHead>
              ))}
            </TableRow>
          </TableHeader>
          <TableBody>
            {paginatedData.map((row, rowIdx) => (
              <TableRow key={rowIdx}>
                {columns.map((col, colIdx) => (
                  <TableCell key={`${rowIdx}-${colIdx}`}>
                    {col.render ? col.render(row[col.key], row) : row[col.key]}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </div>
      {data.length > pageSize && (
        <div className="mt-4 text-sm text-muted-foreground">
          Showing {paginatedData.length} of {data.length} results
        </div>
      )}
    </DashboardCard>
  )
})

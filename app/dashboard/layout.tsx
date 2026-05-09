'use client'

import { MainLayout } from '@/components/layout/main-layout'
import { ReactNode } from 'react'

export default function DashboardLayout({
  children,
}: {
  children: ReactNode
}) {
  return <MainLayout>{children}</MainLayout>
}

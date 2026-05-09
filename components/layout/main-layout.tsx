'use client'

import { ReactNode, memo } from 'react'
import { Navbar } from '@/components/navbar'
import { Sidebar } from '@/components/sidebar'

interface MainLayoutProps {
  children: ReactNode
}

const MainContent = memo(function MainContent({ children }: { children: ReactNode }) {
  return (
    <main className="flex-1 overflow-auto lg:ml-0 scroll-smooth">
      <div className="p-4 sm:p-6 lg:p-8 max-w-7xl mx-auto">
        {children}
      </div>
    </main>
  )
})

export function MainLayout({ children }: MainLayoutProps) {
  return (
    <div className="flex flex-col h-screen bg-background overflow-hidden">
      <Navbar />
      <div className="flex flex-1 overflow-hidden">
        <Sidebar />
        <MainContent>{children}</MainContent>
      </div>
    </div>
  )
}

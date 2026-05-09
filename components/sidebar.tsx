'use client'

import { useState, memo, useCallback } from 'react'
import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { Menu, X, LayoutDashboard, FileText, PieChart, BarChart3, Stethoscope, Beaker, Home } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

const navItems = [
  { href: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { href: '/dashboard/assessment', label: 'Patient Assessment', icon: Stethoscope },
  { href: '/dashboard/lab-results', label: 'Lab Results', icon: Beaker },
  { href: '/dashboard/risk-predictions', label: 'Risk Predictions', icon: PieChart },
  { href: '/dashboard/analytics', label: 'Analytics', icon: BarChart3 },
  { href: '/dashboard/reports', label: 'Reports', icon: FileText },
]

// Memoized nav link component
const NavLink = memo(function NavLink({ 
  item, 
  isActive, 
  onClose 
}: { 
  item: typeof navItems[0]
  isActive: boolean
  onClose: () => void
}) {
  const Icon = item.icon
  return (
    <Link key={item.href} href={item.href}>
      <Button
        variant="ghost"
        className={cn(
          'w-full justify-start gap-3 hover:bg-sidebar-accent',
          isActive && 'bg-sidebar-primary text-sidebar-primary-foreground hover:bg-sidebar-primary'
        )}
        onClick={onClose}
      >
        <Icon className="w-4 h-4 flex-shrink-0" />
        <span className="text-sm">{item.label}</span>
      </Button>
    </Link>
  )
})

export function Sidebar() {
  const [isOpen, setIsOpen] = useState(false)
  const pathname = usePathname()

  const handleClose = useCallback(() => {
    setIsOpen(false)
  }, [])

  const handleToggle = useCallback(() => {
    setIsOpen(prev => !prev)
  }, [])

  return (
    <>
      {/* Mobile menu button */}
      <Button
        variant="ghost"
        size="sm"
        onClick={handleToggle}
        className="fixed bottom-4 right-4 lg:hidden z-40 rounded-full w-12 h-12 bg-primary text-primary-foreground hover:bg-primary/90 hover:text-primary-foreground"
      >
        {isOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
      </Button>

      {/* Sidebar */}
      <aside
        className={cn(
          'fixed left-0 top-16 h-[calc(100vh-4rem)] w-64 border-r border-border bg-sidebar overflow-y-auto transition-transform duration-200 ease-out lg:relative lg:top-0 lg:translate-x-0 z-50',
          isOpen ? 'translate-x-0' : '-translate-x-full'
        )}
      >
        <nav className="space-y-2 p-4">
          {/* Back to Home Link */}
          <Link href="/">
            <Button
              variant="ghost"
              className="w-full justify-start gap-3 hover:bg-sidebar-accent mb-4 border border-border"
              onClick={handleClose}
            >
              <Home className="w-4 h-4 flex-shrink-0" />
              <span className="text-sm">Back to Home</span>
            </Button>
          </Link>

          {/* Dashboard Navigation */}
          {navItems.map((item) => {
            const isActive = pathname === item.href || pathname.startsWith(item.href + '/')
            return (
              <NavLink 
                key={item.href} 
                item={item} 
                isActive={isActive} 
                onClose={handleClose}
              />
            )
          })}
        </nav>
      </aside>

      {/* Mobile overlay */}
      {isOpen && (
        <div
          className="fixed inset-0 top-16 bg-black/50 lg:hidden z-40 animate-in fade-in duration-200"
          onClick={handleClose}
          aria-hidden="true"
        />
      )}
    </>
  )
}

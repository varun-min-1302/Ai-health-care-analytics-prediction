'use client'

import { Bell, LogOut, Settings, Sun, Moon, Home } from 'lucide-react'
import { useTheme } from 'next-themes'
import { Button } from '@/components/ui/button'
import Link from 'next/link'
import { useEffect, useState, memo, useCallback } from 'react'
import { usePathname } from 'next/navigation'

const ThemeToggle = memo(function ThemeToggle({ theme, onThemeChange }: { theme: string | undefined, onThemeChange: (theme: string) => void }) {
  return (
    <Button
      variant="ghost"
      size="sm"
      onClick={() => onThemeChange(theme === 'dark' ? 'light' : 'dark')}
      className="px-2"
    >
      {theme === 'dark' ? (
        <Sun className="w-4 h-4" />
      ) : (
        <Moon className="w-4 h-4" />
      )}
    </Button>
  )
})

const NavbarActions = memo(function NavbarActions({ mounted }: { mounted: boolean }) {
  return (
    <div className="flex items-center gap-2 sm:gap-4">
      {mounted && <ThemeToggle />}

      <Button
        variant="ghost"
        size="sm"
        className="px-2"
        aria-label="Notifications"
      >
        <Bell className="w-4 h-4" />
      </Button>

      <Link href="/dashboard/settings">
        <Button
          variant="ghost"
          size="sm"
          className="px-2"
          aria-label="Settings"
        >
          <Settings className="w-4 h-4" />
        </Button>
      </Link>

      <Button
        variant="ghost"
        size="sm"
        className="px-2"
        aria-label="Logout"
      >
        <LogOut className="w-4 h-4" />
      </Button>
    </div>
  )
})

export function Navbar() {
  const { theme, setTheme } = useTheme()
  const [mounted, setMounted] = useState(false)
  const pathname = usePathname()
  const isInDashboard = pathname?.startsWith('/dashboard')

  useEffect(() => {
    setMounted(true)
  }, [])

  const handleThemeChange = useCallback((newTheme: string) => {
    setTheme(newTheme)
  }, [setTheme])

  return (
    <nav className="sticky top-0 z-50 w-full border-b border-border bg-card/95 backdrop-blur">
      <div className="flex h-16 items-center justify-between px-4 sm:px-6">
        <Link href="/" className="flex items-center gap-2 hover:opacity-80 transition-opacity">
          <div className="w-8 h-8 rounded-lg bg-primary flex items-center justify-center">
            <span className="text-primary-foreground font-bold text-sm">HI</span>
          </div>
          <span className="font-semibold text-lg hidden sm:inline">HealthInsight</span>
        </Link>

        {mounted ? (
          <div className="flex items-center gap-1 sm:gap-2">
            {/* Home button - only show in dashboard */}
            {isInDashboard && (
              <Link href="/">
                <Button
                  variant="ghost"
                  size="sm"
                  className="px-2 sm:px-3"
                  aria-label="Home"
                  title="Back to Home"
                >
                  <Home className="w-4 h-4" />
                  <span className="ml-2 hidden md:inline">Home</span>
                </Button>
              </Link>
            )}

            <ThemeToggle theme={theme} onThemeChange={handleThemeChange} />

            <Button
              variant="ghost"
              size="sm"
              className="px-2"
              aria-label="Notifications"
              title="Notifications"
            >
              <Bell className="w-4 h-4" />
            </Button>

            <Link href="/dashboard/settings">
              <Button
                variant="ghost"
                size="sm"
                className="px-2"
                aria-label="Settings"
                title="Settings"
              >
                <Settings className="w-4 h-4" />
              </Button>
            </Link>

            <Button
              variant="ghost"
              size="sm"
              className="px-2"
              aria-label="Logout"
              title="Logout"
            >
              <LogOut className="w-4 h-4" />
            </Button>
          </div>
        ) : null}
      </div>
    </nav>
  )
}

'use client'

import { useTheme } from 'next-themes'
import { DashboardCard } from '@/components/dashboard-card'
import { Button } from '@/components/ui/button'
import { Label } from '@/components/ui/label'
import { Checkbox } from '@/components/ui/checkbox'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { toast } from 'sonner'
import { Moon, Sun, Bell, Lock, Database, Info } from 'lucide-react'

export default function SettingsPage() {
  const { theme, setTheme } = useTheme()

  const handleSave = () => {
    toast.success('Settings saved successfully!')
  }

  return (
    <div className="space-y-8 max-w-4xl">
      <div>
        <h1 className="text-3xl font-bold">Settings</h1>
        <p className="text-muted-foreground mt-2">Manage your account and application preferences</p>
      </div>

      {/* Appearance Settings */}
      <DashboardCard
        title="Appearance"
        description="Customize how the application looks"
        headerAction={
          <Button variant="outline" size="sm" onClick={handleSave}>
            Save
          </Button>
        }
      >
        <div className="space-y-6">
          <div>
            <Label className="text-base font-semibold mb-4 block">Theme</Label>
            <div className="flex gap-4">
              <button
                onClick={() => setTheme('light')}
                className={`flex flex-col items-center gap-2 p-4 rounded-lg border-2 cursor-pointer transition-all ${
                  theme === 'light'
                    ? 'border-primary bg-muted'
                    : 'border-border hover:border-primary'
                }`}
              >
                <Sun className="w-6 h-6" />
                <span className="text-sm font-medium">Light</span>
              </button>
              <button
                onClick={() => setTheme('dark')}
                className={`flex flex-col items-center gap-2 p-4 rounded-lg border-2 cursor-pointer transition-all ${
                  theme === 'dark'
                    ? 'border-primary bg-muted'
                    : 'border-border hover:border-primary'
                }`}
              >
                <Moon className="w-6 h-6" />
                <span className="text-sm font-medium">Dark</span>
              </button>
              <button
                onClick={() => setTheme('system')}
                className={`flex flex-col items-center gap-2 p-4 rounded-lg border-2 cursor-pointer transition-all ${
                  theme === 'system'
                    ? 'border-primary bg-muted'
                    : 'border-border hover:border-primary'
                }`}
              >
                <Info className="w-6 h-6" />
                <span className="text-sm font-medium">System</span>
              </button>
            </div>
          </div>
        </div>
      </DashboardCard>

      {/* Notification Settings */}
      <DashboardCard
        title="Notifications"
        description="Configure notification preferences"
        headerAction={
          <Button variant="outline" size="sm" onClick={handleSave}>
            Save
          </Button>
        }
      >
        <div className="space-y-4">
          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Bell className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Email Notifications</p>
                <p className="text-sm text-muted-foreground">Receive emails for important updates</p>
              </div>
            </div>
            <Checkbox defaultChecked className="cursor-pointer" />
          </div>

          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Bell className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Risk Alerts</p>
                <p className="text-sm text-muted-foreground">Notify when high-risk patients are identified</p>
              </div>
            </div>
            <Checkbox defaultChecked className="cursor-pointer" />
          </div>

          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Bell className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Assessment Reminders</p>
                <p className="text-sm text-muted-foreground">Remind about pending assessments</p>
              </div>
            </div>
            <Checkbox className="cursor-pointer" />
          </div>

          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Bell className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Weekly Summary</p>
                <p className="text-sm text-muted-foreground">Receive weekly analytics summary</p>
              </div>
            </div>
            <Checkbox defaultChecked className="cursor-pointer" />
          </div>
        </div>
      </DashboardCard>

      {/* Prediction Settings */}
      <DashboardCard
        title="Prediction Settings"
        description="Configure AI model parameters"
        headerAction={
          <Button variant="outline" size="sm" onClick={handleSave}>
            Save
          </Button>
        }
      >
        <div className="space-y-6">
          <div>
            <Label className="text-base font-semibold mb-3 block">Risk Score Threshold</Label>
            <p className="text-sm text-muted-foreground mb-3">
              Threshold for high-risk classification
            </p>
            <Select defaultValue="60">
              <SelectTrigger className="w-full sm:w-48">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="50">50 (Sensitive)</SelectItem>
                <SelectItem value="60">60 (Standard)</SelectItem>
                <SelectItem value="70">70 (Conservative)</SelectItem>
                <SelectItem value="80">80 (Very Conservative)</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div>
            <Label className="text-base font-semibold mb-3 block">Model Version</Label>
            <p className="text-sm text-muted-foreground mb-3">
              AI model version for predictions
            </p>
            <Select defaultValue="v3.2">
              <SelectTrigger className="w-full sm:w-48">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="v3.2">v3.2 (Latest - 94.2% accuracy)</SelectItem>
                <SelectItem value="v3.1">v3.1 (Previous - 92.8% accuracy)</SelectItem>
                <SelectItem value="v3.0">v3.0 (Stable - 91.5% accuracy)</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div>
            <Label className="text-base font-semibold mb-3 block">Confidence Threshold</Label>
            <p className="text-sm text-muted-foreground mb-3">
              Minimum confidence for predictions
            </p>
            <Select defaultValue="80">
              <SelectTrigger className="w-full sm:w-48">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="70">70% (Lower confidence)</SelectItem>
                <SelectItem value="80">80% (Standard)</SelectItem>
                <SelectItem value="90">90% (High confidence)</SelectItem>
                <SelectItem value="95">95% (Very high confidence)</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </div>
      </DashboardCard>

      {/* Security & Privacy */}
      <DashboardCard
        title="Security & Privacy"
        description="Manage data protection and access control"
        headerAction={
          <Button variant="outline" size="sm" onClick={handleSave}>
            Save
          </Button>
        }
      >
        <div className="space-y-4">
          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Lock className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Two-Factor Authentication</p>
                <p className="text-sm text-muted-foreground">Require 2FA for account access</p>
              </div>
            </div>
            <Checkbox defaultChecked className="cursor-pointer" />
          </div>

          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Lock className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Session Timeout</p>
                <p className="text-sm text-muted-foreground">Automatically log out after inactivity</p>
              </div>
            </div>
            <Checkbox defaultChecked className="cursor-pointer" />
          </div>

          <div className="flex items-center justify-between p-3 bg-muted/50 rounded-lg">
            <div className="flex items-center gap-3">
              <Lock className="w-5 h-5 text-primary" />
              <div>
                <p className="font-medium">Data Encryption</p>
                <p className="text-sm text-muted-foreground">End-to-end encryption for patient data</p>
              </div>
            </div>
            <Checkbox defaultChecked disabled className="cursor-pointer" />
          </div>

          <div>
            <Label className="text-base font-semibold mb-3 block mt-6">Session Timeout Duration</Label>
            <Select defaultValue="30">
              <SelectTrigger className="w-full sm:w-48">
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="15">15 minutes</SelectItem>
                <SelectItem value="30">30 minutes</SelectItem>
                <SelectItem value="60">1 hour</SelectItem>
                <SelectItem value="120">2 hours</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </div>
      </DashboardCard>

      {/* Data Management */}
      <DashboardCard
        title="Data Management"
        description="Import, export, and manage your data"
        headerAction={
          <Button variant="outline" size="sm" onClick={handleSave}>
            Save
          </Button>
        }
      >
        <div className="space-y-4">
          <div>
            <p className="font-medium mb-3">Export Data</p>
            <p className="text-sm text-muted-foreground mb-4">
              Download all your patient data and assessments
            </p>
            <div className="flex gap-2">
              <Button variant="outline">Export CSV</Button>
              <Button variant="outline">Export JSON</Button>
            </div>
          </div>

          <div className="border-t border-border pt-4">
            <p className="font-medium mb-3">Import Data</p>
            <p className="text-sm text-muted-foreground mb-4">
              Import patient data from external systems
            </p>
            <Button variant="outline">Import CSV</Button>
          </div>

          <div className="border-t border-border pt-4">
            <p className="font-medium mb-3">Backup</p>
            <p className="text-sm text-muted-foreground mb-4">
              Last backup: December 15, 2024 at 10:30 AM
            </p>
            <Button variant="outline">Create Backup</Button>
          </div>
        </div>
      </DashboardCard>

      {/* System Information */}
      <DashboardCard
        title="System Information"
        description="About HealthInsight Analytics"
        className="bg-muted/50"
      >
        <div className="space-y-3 text-sm">
          <div className="flex justify-between">
            <span className="text-muted-foreground">Application Version</span>
            <span className="font-medium">1.0.0</span>
          </div>
          <div className="flex justify-between">
            <span className="text-muted-foreground">Model Version</span>
            <span className="font-medium">v3.2</span>
          </div>
          <div className="flex justify-between">
            <span className="text-muted-foreground">Last Updated</span>
            <span className="font-medium">December 10, 2024</span>
          </div>
          <div className="flex justify-between">
            <span className="text-muted-foreground">Support</span>
            <a href="#" className="font-medium text-primary hover:underline">
              contact@healthinsight.com
            </a>
          </div>
        </div>
      </DashboardCard>
    </div>
  )
}

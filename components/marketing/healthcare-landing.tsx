'use client'

import Link from 'next/link'
import { ArrowRight, Sparkles } from 'lucide-react'
import dynamic from 'next/dynamic'
import { Suspense } from 'react'

// Lazy load Orb for better performance
const Orb = dynamic(() => import('@/components/orb'), {
  ssr: false,
  loading: () => null
})

export function HealthcareLanding() {
  return (
    <div className="min-h-screen bg-[#070A0F] text-white overflow-x-hidden">
      {/* Nav */}
      <header className="sticky top-0 z-50 border-b border-white/10 bg-[#070A0F]/60 backdrop-blur-xl">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4 md:px-6">
          <Link href="/" className="flex items-center gap-2">
            <span className="inline-flex h-9 w-9 items-center justify-center rounded-2xl bg-gradient-to-tr from-emerald-300 to-sky-300 text-[11px] font-black text-[#070A0F] shadow-lg shadow-emerald-500/25">
              HI
            </span>
            <span className="hidden text-sm font-semibold text-white/90 sm:inline">
              Health Insights AI
            </span>
          </Link>

          <nav className="hidden items-center gap-8 text-sm font-medium text-white/70 md:flex">
            <a href="#home" className="transition hover:text-emerald-200">
              Home
            </a>
            <a href="#features" className="transition hover:text-emerald-200">
              Features
            </a>
            <a href="#about" className="transition hover:text-emerald-200">
              About
            </a>
            <a href="#community" className="transition hover:text-emerald-200">
              Community
            </a>
          </nav>

          <a
            href="#contact"
            className="hidden items-center gap-2 rounded-full border border-white/15 bg-white/5 px-4 py-2 text-sm font-semibold text-white/90 shadow-sm backdrop-blur transition hover:bg-white/10 md:inline-flex"
          >
            Contact
            <ArrowRight className="h-4 w-4 opacity-80" />
          </a>
        </div>
      </header>

      <main className="mx-auto flex max-w-3xl flex-col gap-16 px-4 pb-20 md:px-6">
        {/* Hero Section with Orb Background */}
        <section
          id="home"
          className="relative flex flex-col items-center text-center gap-6 sm:gap-8 py-16 md:py-20 min-h-[700px]"
        >
          {/* WebGL Orb Background - Absolute positioned */}
          <div 
            className="absolute inset-0 pointer-events-none overflow-hidden" 
            style={{ zIndex: 0 }}
          >
            <Suspense fallback={
              <div className="w-full h-full bg-gradient-to-br from-purple-900/20 via-blue-900/20 to-cyan-900/20" />
            }>
              <Orb
                hoverIntensity={1.5}
                rotateOnHover={true}
                hue={180}
                forceHoverState={false}
                backgroundColor="#070A0F"
              />
            </Suspense>
          </div>

          {/* Dark overlay for text readability */}
          <div 
            className="absolute inset-0 bg-gradient-to-b from-transparent via-[#070A0F]/30 to-[#070A0F]/90" 
            style={{ zIndex: 1 }} 
          />

          <div className="space-y-5 px-4 relative" style={{ zIndex: 10 }}>
            <div className="inline-flex items-center gap-2 rounded-full border border-emerald-300/20 bg-emerald-400/10 px-3 py-1.5 text-xs font-medium text-emerald-100 shadow-sm shadow-emerald-500/20 backdrop-blur">
              <Sparkles className="h-3.5 w-3.5 flex-shrink-0" />
              <span className="hidden sm:inline">Explainable Multi‑Disease Risk Prediction</span>
              <span className="sm:hidden">AI Risk Prediction</span>
            </div>

            <div className="space-y-4">
              <h1 className="text-balance text-3xl font-semibold tracking-tight sm:text-4xl md:text-5xl lg:text-6xl">
                Smarter Healthcare Insights{' '}
                <span className="block bg-gradient-to-r from-emerald-200 via-sky-200 to-emerald-100 bg-clip-text text-transparent">
                  Powered by AI
                </span>
              </h1>
              <p className="max-w-xl text-balance text-sm text-white/70 sm:text-base mx-auto px-4">
                AI‑Driven Healthcare Analytics for Explainable Multi‑Disease Risk
                Prediction. Monitor patient health, forecast disease risks, and
                deliver clinician‑friendly explanations in real time.
              </p>
            </div>

            <div className="flex flex-col sm:flex-row flex-wrap items-center justify-center gap-3 px-4">
              <Link
                href="/assessment"
                className="group inline-flex items-center justify-center rounded-full bg-emerald-300 px-6 py-2.5 text-sm font-semibold text-[#070A0F] shadow-lg shadow-emerald-500/25 transition-all duration-200 hover:-translate-y-0.5 hover:bg-emerald-200 hover:shadow-emerald-500/40 w-full sm:w-auto"
              >
                <span className="hidden sm:inline">Start Health Assessment</span>
                <span className="sm:hidden">Get Started</span>
                <span className="ml-2 text-base transition-transform duration-200 group-hover:translate-x-0.5">
                  →
                </span>
              </Link>

              <Link
                href="/dashboard"
                className="inline-flex items-center justify-center rounded-full border border-white/15 bg-white/5 px-6 py-2.5 text-sm font-semibold text-white/90 backdrop-blur transition-all duration-200 hover:bg-white/10 hover:border-white/25 w-full sm:w-auto"
              >
                View Dashboard
              </Link>
            </div>

            <div className="flex flex-wrap justify-center gap-3 sm:gap-4 text-xs text-white/55 px-4">
              <div className="flex items-center gap-2">
                <span className="h-1.5 w-1.5 rounded-full bg-emerald-300 flex-shrink-0" />
                <span className="whitespace-nowrap">Transparent explanations</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="h-1.5 w-1.5 rounded-full bg-sky-300 flex-shrink-0" />
                <span className="whitespace-nowrap">Real‑time analytics</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="h-1.5 w-1.5 rounded-full bg-amber-300 flex-shrink-0" />
                <span className="whitespace-nowrap">Multi‑disease risk scores</span>
              </div>
            </div>
          </div>
        </section>

        {/* How it works */}
        <section
          id="about"
          className="space-y-6 rounded-3xl border border-white/10 bg-white/5 p-5 shadow-inner shadow-black/30 backdrop-blur-xl md:p-7"
        >
          <div className="space-y-2">
            <h2 className="text-lg font-semibold text-white/90 sm:text-xl">
              How it works
            </h2>
            <p className="max-w-2xl text-sm text-white/65">
              A simple workflow from patient data to actionable, explainable
              insights.
            </p>
          </div>

          <ol className="grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
            {[
              {
                label: 'Enter Patient Data',
                desc: 'Securely ingest EHR, wearable, and lab data.',
              },
              {
                label: 'AI Analyzes Health Metrics',
                desc: 'Models learn temporal trends across signals.',
              },
              {
                label: 'Risk Prediction Generated',
                desc: 'Multi‑disease risk scores update in real time.',
              },
              {
                label: 'Doctors Receive Insights',
                desc: 'Dashboards provide rationales and next steps.',
              },
            ].map((step, i) => (
              <li
                key={step.label}
                className="group flex flex-col gap-2 rounded-2xl border border-white/10 bg-white/5 p-4 backdrop-blur-xl transition-all duration-200 hover:-translate-y-1 hover:border-emerald-200/40 hover:shadow-lg hover:shadow-emerald-500/10"
              >
                <div className="inline-flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-tr from-emerald-200 to-sky-200 text-xs font-semibold text-[#070A0F] shadow-sm shadow-emerald-500/20 flex-shrink-0">
                  {i + 1}
                </div>
                <p className="text-sm font-semibold text-white/90">
                  {step.label}
                </p>
                <p className="text-xs text-white/65 leading-relaxed">{step.desc}</p>
              </li>
            ))}
          </ol>
        </section>

        {/* Benefits */}
        <section id="community" className="space-y-6">
          <div className="space-y-2">
            <h2 className="text-lg font-semibold text-white/90 sm:text-xl">
              Benefits
            </h2>
            <p className="max-w-2xl text-sm text-white/65">
              Built for modern clinical and analytics teams.
            </p>
          </div>

          <div className="grid gap-4 sm:grid-cols-2 md:grid-cols-3">
            {[
              {
                title: 'Early disease detection',
                body: 'Identify at‑risk patients earlier using longitudinal patterns and continuous signals.',
              },
              {
                title: 'Data‑driven healthcare decisions',
                body: 'Transparent risk drivers support confident care decisions and better patient outcomes.',
              },
              {
                title: 'Real‑time health analytics',
                body: 'Monitor cohorts, prioritize interventions, and track impact as new data arrives.',
              },
            ].map((b) => (
              <div
                key={b.title}
                className="rounded-2xl border border-white/10 bg-white/5 p-5 text-sm text-white/80 shadow-sm shadow-black/20 backdrop-blur-xl transition-all duration-200 hover:border-white/20 hover:bg-white/10"
              >
                <p className="mb-2 text-sm font-semibold text-white/90">
                  {b.title}
                </p>
                <p className="text-xs text-white/65 leading-relaxed">{b.body}</p>
              </div>
            ))}
          </div>
        </section>

        {/* Footer / contact anchor */}
        <footer
          id="contact"
          className="flex flex-col items-center justify-between gap-4 border-t border-white/10 py-10 text-xs text-white/55 md:flex-row"
        >
          <p>
            © {new Date().getFullYear()} AI‑Driven Healthcare Analytics. All
            rights reserved.
          </p>
          <div className="flex items-center gap-4">
            <Link className="transition hover:text-white/80" href="/dashboard">
              Dashboard
            </Link>
            <a className="transition hover:text-white/80" href="#home">
              Back to top
            </a>
          </div>
        </footer>
      </main>
    </div>
  )
}

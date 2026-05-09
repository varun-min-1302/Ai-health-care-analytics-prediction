import { NextResponse } from 'next/server'
import { EMPTY_ANALYTICS_DATA } from '@/lib/analytics'

const BACKEND_BASE_URL =
  process.env.BACKEND_API_BASE_URL?.replace(/\/$/, '') ?? 'http://localhost:8000'
const BACKEND_ANALYTICS_URL = `${BACKEND_BASE_URL}/api/v1/analytics`
const isDevelopment = process.env.NODE_ENV !== 'production'

function buildFallbackResponse(cause: string) {
  return NextResponse.json({
    success: false,
    data: EMPTY_ANALYTICS_DATA,
    meta: {
      isFallback: true,
      message: `Cannot connect to the backend at ${BACKEND_ANALYTICS_URL}. Showing empty analytics data in development.`,
      cause,
    },
  })
}

export async function GET() {
  try {
    const response = await fetch(BACKEND_ANALYTICS_URL, {
      cache: 'no-store',
    })

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}))
      const errorMessage =
        typeof errorData.detail === 'string'
          ? errorData.detail
          : typeof errorData.error === 'string'
            ? errorData.error
            : 'Failed to fetch analytics'

      return NextResponse.json(
        { error: errorMessage },
        { status: response.status }
      )
    }

    const data = await response.json()
    return NextResponse.json(data)
  } catch (error) {
    const message = error instanceof Error && error.message.trim() ? error.message : 'Unknown error'

    if (isDevelopment) {
      console.warn('Analytics backend unavailable, serving fallback data:', message)
      return buildFallbackResponse(message)
    }

    console.error('Error fetching analytics:', error)
    return NextResponse.json(
      { error: message || 'Internal server error' },
      { status: 503 }
    )
  }
}

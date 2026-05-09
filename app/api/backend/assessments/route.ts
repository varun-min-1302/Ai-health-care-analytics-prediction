import { NextResponse } from 'next/server'

const BACKEND_BASE_URL =
  process.env.BACKEND_API_BASE_URL?.replace(/\/$/, '') ?? 'http://localhost:8000'

export async function POST(request: Request) {
  try {
    const body = await request.json()
    
    const response = await fetch(`${BACKEND_BASE_URL}/api/v1/assessments`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(body),
    })

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}))
      return NextResponse.json(
        { error: errorData.detail || 'Failed to save assessment' },
        { status: response.status }
      )
    }

    const data = await response.json()
    return NextResponse.json(data)
  } catch (error: any) {
    console.error('Error saving assessment:', error)
    return NextResponse.json(
      { error: error.message || 'Internal server error' },
      { status: 500 }
    )
  }
}

export async function GET(request: Request) {
  try {
    const { searchParams } = new URL(request.url)
    const assessmentId = searchParams.get('id')
    
    if (assessmentId) {
      const response = await fetch(`${BACKEND_BASE_URL}/api/v1/assessments/${assessmentId}`)
      
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}))
        return NextResponse.json(
          { error: errorData.detail || 'Failed to fetch assessment' },
          { status: response.status }
        )
      }

      const data = await response.json()
      return NextResponse.json(data)
    } else {
      const limit = searchParams.get('limit') || '50'
      const response = await fetch(`${BACKEND_BASE_URL}/api/v1/assessments?limit=${limit}`)
      
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}))
        return NextResponse.json(
          { error: errorData.detail || 'Failed to fetch assessments' },
          { status: response.status }
        )
      }

      const data = await response.json()
      return NextResponse.json(data)
    }
  } catch (error: any) {
    console.error('Error fetching assessments:', error)
    return NextResponse.json(
      { error: error.message || 'Internal server error' },
      { status: 500 }
    )
  }
}

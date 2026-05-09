import { NextResponse } from 'next/server'

const BACKEND_BASE_URL =
  process.env.BACKEND_API_BASE_URL?.replace(/\/$/, '') ?? 'http://localhost:8000'

const BACKEND_PREDICT_URL = `${BACKEND_BASE_URL}/api/v1/predict`

type ParsedErrorBody = {
  rawText: string
  parsedBody: unknown
}

function buildErrorMessage(detail: unknown, fallback: string): string {
  if (typeof detail === 'string' && detail.trim()) {
    return detail
  }

  if (Array.isArray(detail) && detail.length > 0) {
    const firstDetail = detail[0]
    if (typeof firstDetail === 'string' && firstDetail.trim()) {
      return firstDetail
    }

    if (
      firstDetail &&
      typeof firstDetail === 'object' &&
      'msg' in firstDetail &&
      typeof firstDetail.msg === 'string'
    ) {
      return firstDetail.msg
    }
  }

  if (detail && typeof detail === 'object') {
    if ('message' in detail && typeof detail.message === 'string' && detail.message.trim()) {
      return detail.message
    }

    if ('error' in detail && typeof detail.error === 'string' && detail.error.trim()) {
      return detail.error
    }
  }

  return fallback
}

async function parseErrorBody(response: Response): Promise<ParsedErrorBody> {
  const rawText = await response.text()

  if (!rawText) {
    return {
      rawText,
      parsedBody: null,
    }
  }

  try {
    return {
      rawText,
      parsedBody: JSON.parse(rawText),
    }
  } catch {
    return {
      rawText,
      parsedBody: null,
    }
  }
}

export async function POST(request: Request) {
  let requestBody: unknown

  try {
    requestBody = await request.json()
  } catch {
    return NextResponse.json(
      {
        detail: {
          error: 'invalid_request',
          message: 'Request body must be valid JSON.',
        },
      },
      { status: 400 }
    )
  }

  try {
    const upstreamResponse = await fetch(BACKEND_PREDICT_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify(requestBody),
      cache: 'no-store',
    })

    if (!upstreamResponse.ok) {
      const { rawText, parsedBody } = await parseErrorBody(upstreamResponse)
      const detail =
        parsedBody && typeof parsedBody === 'object' && 'detail' in parsedBody
          ? parsedBody.detail
          : parsedBody

      return NextResponse.json(
        {
          detail: {
            error: 'backend_request_failed',
            message: buildErrorMessage(
              detail,
              `Backend request failed with status ${upstreamResponse.status}.`
            ),
            status: upstreamResponse.status,
            upstream: parsedBody ?? rawText ?? null,
          },
        },
        { status: upstreamResponse.status }
      )
    }

    const responseData = await upstreamResponse.json()
    return NextResponse.json(responseData, { status: 200 })
  } catch (error) {
    const message =
      error instanceof Error && error.message.trim()
        ? error.message
        : 'Unknown network error while contacting the backend.'

    return NextResponse.json(
      {
        detail: {
          error: 'backend_unavailable',
          message: `Cannot connect to the backend at ${BACKEND_PREDICT_URL}. Start the FastAPI server and try again.`,
          cause: message,
        },
      },
      { status: 503 }
    )
  }
}

export interface AnalyticsData {
  total_patients: number
  total_assessments: number
  average_risk_score: number
  risk_distribution: Record<string, number>
  recent_assessments: unknown[]
}

export const EMPTY_ANALYTICS_DATA: AnalyticsData = {
  total_patients: 0,
  total_assessments: 0,
  average_risk_score: 0,
  risk_distribution: {},
  recent_assessments: [],
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null
}

function readNumber(value: unknown): number {
  return typeof value === 'number' && Number.isFinite(value) ? value : 0
}

function readRiskDistribution(value: unknown): Record<string, number> {
  if (!isRecord(value)) {
    return {}
  }

  return Object.entries(value).reduce<Record<string, number>>((distribution, [key, entryValue]) => {
    if (typeof entryValue === 'number' && Number.isFinite(entryValue)) {
      distribution[key] = entryValue
    }

    return distribution
  }, {})
}

export function normalizeAnalyticsData(payload: unknown): AnalyticsData {
  const source =
    isRecord(payload) && 'data' in payload && isRecord(payload.data) ? payload.data : payload

  if (!isRecord(source)) {
    return EMPTY_ANALYTICS_DATA
  }

  return {
    total_patients: readNumber(source.total_patients),
    total_assessments: readNumber(source.total_assessments),
    average_risk_score: readNumber(source.average_risk_score),
    risk_distribution: readRiskDistribution(source.risk_distribution),
    recent_assessments: Array.isArray(source.recent_assessments) ? source.recent_assessments : [],
  }
}

export function extractAnalyticsMessage(payload: unknown, fallback: string): string {
  if (!isRecord(payload)) {
    return fallback
  }

  if (typeof payload.error === 'string' && payload.error.trim()) {
    return payload.error
  }

  if (isRecord(payload.detail)) {
    if (typeof payload.detail.message === 'string' && payload.detail.message.trim()) {
      return payload.detail.message
    }

    if (typeof payload.detail.error === 'string' && payload.detail.error.trim()) {
      return payload.detail.error
    }
  }

  return fallback
}

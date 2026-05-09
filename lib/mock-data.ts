export const dashboardStats = {
  totalPatients: 2543,
  activeAssessments: 84,
  highRiskPatients: 12,
  modelAccuracy: 94.2,
  predictionsThisWeek: 156,
  averageRiskScore: 32.5,
}

export const riskDistribution = [
  { name: 'Low Risk', value: 68, fill: '#10B981' },
  { name: 'Medium Risk', value: 24, fill: '#F59E0B' },
  { name: 'High Risk', value: 8, fill: '#EF4444' },
]

export const diseaseRisks = [
  { name: 'Diabetes', probability: 25 },
  { name: 'Heart Disease', probability: 18 },
  { name: 'Hypertension', probability: 35 },
  { name: 'Kidney Disease', probability: 12 },
  { name: 'Stroke', probability: 15 },
]

export const trendData = [
  { month: 'Jan', riskScore: 34, assessments: 124 },
  { month: 'Feb', riskScore: 32, assessments: 142 },
  { month: 'Mar', riskScore: 35, assessments: 156 },
  { month: 'Apr', riskScore: 33, assessments: 168 },
  { month: 'May', riskScore: 31, assessments: 185 },
  { month: 'Jun', riskScore: 28, assessments: 201 },
]

export const recentAssessments = [
  {
    id: '1',
    patientName: 'John Smith',
    date: '2024-12-15',
    riskLevel: 'high',
    riskScore: 72,
    status: 'Pending Review',
  },
  {
    id: '2',
    patientName: 'Sarah Johnson',
    date: '2024-12-14',
    riskLevel: 'low',
    riskScore: 18,
    status: 'Completed',
  },
  {
    id: '3',
    patientName: 'Michael Brown',
    date: '2024-12-14',
    riskLevel: 'medium',
    riskScore: 42,
    status: 'In Progress',
  },
  {
    id: '4',
    patientName: 'Emma Wilson',
    date: '2024-12-13',
    riskLevel: 'low',
    riskScore: 22,
    status: 'Completed',
  },
  {
    id: '5',
    patientName: 'David Miller',
    date: '2024-12-13',
    riskLevel: 'high',
    riskScore: 65,
    status: 'Pending Review',
  },
]

export const modelMetrics = [
  { metric: 'Accuracy', value: 94.2 },
  { metric: 'Precision', value: 91.8 },
  { metric: 'Recall', value: 89.5 },
  { metric: 'F1 Score', value: 90.6 },
]

export const departmentStats = [
  { name: 'Cardiology', patients: 456, riskAvg: 35 },
  { name: 'Endocrinology', patients: 389, riskAvg: 42 },
  { name: 'Nephrology', patients: 234, riskAvg: 28 },
  { name: 'Neurology', patients: 312, riskAvg: 32 },
]

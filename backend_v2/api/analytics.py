"""
Dashboard analytics API endpoints
"""

from fastapi import APIRouter, HTTPException
from database.connection import db
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("")
async def get_analytics():
    """
    Get dashboard analytics data
    Returns: total patients, total assessments, risk distribution, average risk score
    """
    try:
        analytics = db.get_analytics()
        return {
            "success": True,
            "data": {
                "total_patients": analytics['total_patients'],
                "total_assessments": analytics['total_assessments'],
                "average_risk_score": analytics['average_risk_score'],
                "risk_distribution": analytics['risk_distribution'],
                "recent_assessments": [dict(a) for a in analytics['recent_assessments']]
            }
        }
    except Exception as e:
        logger.error(f"Error getting analytics: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get analytics: {str(e)}")

@router.get("/risk-trends")
async def get_risk_trends():
    """Get risk trends over time"""
    try:
        with db.get_cursor() as cursor:
            # Get daily risk scores for the last 30 days (SQLite compatible)
            cursor.execute("""
                SELECT 
                    DATE(created_at) as date,
                    AVG(overall_risk_score) as avg_score,
                    COUNT(*) as count
                FROM assessments
                WHERE created_at >= date('now', '-30 days')
                GROUP BY DATE(created_at)
                ORDER BY date
            """)
            
            trends = cursor.fetchall()
            
            return {
                "success": True,
                "data": {
                    "trends": [dict(t) for t in trends]
                }
            }
    except Exception as e:
        logger.error(f"Error getting risk trends: {e}")
        raise HTTPException(status_code=500, detail=str(e))

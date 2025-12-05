"""
API routes for task-related operations.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from app.api.dependencies import get_current_user_id
from app.services.task_service import rollover_today_to_tomorrow, get_user_task_summary


router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@router.post("/rollover-today-to-tomorrow")
async def rollover_tasks() -> Dict[str, Any]:
    """
    Rollover incomplete tasks from today to tomorrow for all users.
    
    This is an admin operation that uses service role key to bypass RLS.
    """
    result = rollover_today_to_tomorrow()
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=result["error"]
        )
    
    return result


@router.get("/summary")
async def get_task_summary(
    user_id: str = Depends(get_current_user_id)
) -> Dict[str, Any]:
    """
    Get task summary statistics for the current user.
    
    Returns:
        Dict with status counts, moved tasks count, and total
    """
    summary = get_user_task_summary(user_id)
    
    if "error" in summary:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=summary["error"]
        )
    
    return summary


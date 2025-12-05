"""
Business logic for task operations.
Handles batch operations and advanced task management.
"""
from datetime import date, datetime, timedelta
from typing import List, Dict, Any
from app.services.supabase_client import get_supabase_client


def rollover_today_to_tomorrow() -> Dict[str, Any]:
    """
    Rollover incomplete tasks from today to tomorrow.
    
    For all users, finds tasks where:
    - status != 'done'
    - due_date = today
    
    Updates them to:
    - due_date = tomorrow
    - moved_from_date = today
    
    Returns:
        Dict containing count of updated tasks and any errors
    """
    supabase = get_supabase_client()
    today = date.today()
    tomorrow = today + timedelta(days=1)
    
    try:
        # Find all incomplete tasks due today
        response = supabase.table("tasks").select("id").eq(
            "due_date", today.isoformat()
        ).neq("status", "done").execute()
        
        task_ids = [task["id"] for task in response.data]
        
        if not task_ids:
            return {"updated_count": 0, "message": "No tasks to rollover"}
        
        # Update tasks
        update_response = supabase.table("tasks").update({
            "due_date": tomorrow.isoformat(),
            "moved_from_date": today.isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }).in_("id", task_ids).execute()
        
        updated_count = len(update_response.data) if update_response.data else 0
        
        return {
            "updated_count": updated_count,
            "message": f"Successfully rolled over {updated_count} tasks"
        }
    except Exception as e:
        return {
            "updated_count": 0,
            "error": str(e),
            "message": "Failed to rollover tasks"
        }


def get_user_task_summary(user_id: str) -> Dict[str, Any]:
    """
    Get aggregated task statistics for a specific user.
    
    Args:
        user_id: UUID of the user
        
    Returns:
        Dict containing task counts by status and moved tasks count
    """
    supabase = get_supabase_client()
    today = date.today().isoformat()
    
    try:
        # Get all tasks for today for this user
        response = supabase.table("tasks").select(
            "status, moved_from_date"
        ).eq("user_id", user_id).eq("due_date", today).execute()
        
        tasks = response.data if response.data else []
        
        # Count by status
        status_counts = {
            "todo": 0,
            "in_progress": 0,
            "done": 0
        }
        
        moved_count = 0
        
        for task in tasks:
            status = task.get("status", "todo")
            if status in status_counts:
                status_counts[status] += 1
            
            if task.get("moved_from_date"):
                moved_count += 1
        
        return {
            "status_counts": status_counts,
            "moved_count": moved_count,
            "total": len(tasks)
        }
    except Exception as e:
        return {
            "error": str(e),
            "status_counts": {"todo": 0, "in_progress": 0, "done": 0},
            "moved_count": 0,
            "total": 0
        }


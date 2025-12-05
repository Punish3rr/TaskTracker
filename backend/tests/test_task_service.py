"""
Unit tests for task service operations.
"""
import pytest
from datetime import date, timedelta
from unittest.mock import Mock, patch
from app.services.task_service import rollover_today_to_tomorrow, get_user_task_summary


@patch('app.services.task_service.get_supabase_client')
def test_rollover_today_to_tomorrow_success(mock_get_client):
    """Test successful rollover of tasks."""
    # Mock Supabase client
    mock_client = Mock()
    mock_get_client.return_value = mock_client
    
    # Mock response for selecting tasks
    mock_client.table.return_value.select.return_value.eq.return_value.neq.return_value.execute.return_value.data = [
        {'id': 'task1'},
        {'id': 'task2'},
    ]
    
    # Mock response for updating tasks
    mock_client.table.return_value.update.return_value.in_.return_value.execute.return_value.data = [
        {'id': 'task1'},
        {'id': 'task2'},
    ]
    
    result = rollover_today_to_tomorrow()
    
    assert result['updated_count'] == 2
    assert 'error' not in result


@patch('app.services.task_service.get_supabase_client')
def test_rollover_today_to_tomorrow_no_tasks(mock_get_client):
    """Test rollover when there are no tasks to rollover."""
    mock_client = Mock()
    mock_get_client.return_value = mock_client
    
    mock_client.table.return_value.select.return_value.eq.return_value.neq.return_value.execute.return_value.data = []
    
    result = rollover_today_to_tomorrow()
    
    assert result['updated_count'] == 0
    assert 'No tasks to rollover' in result['message']


@patch('app.services.task_service.get_supabase_client')
def test_get_user_task_summary(mock_get_client):
    """Test getting user task summary."""
    mock_client = Mock()
    mock_get_client.return_value = mock_client
    
    today = date.today().isoformat()
    mock_client.table.return_value.select.return_value.eq.return_value.eq.return_value.execute.return_value.data = [
        {'status': 'todo', 'moved_from_date': None},
        {'status': 'in_progress', 'moved_from_date': today},
        {'status': 'done', 'moved_from_date': None},
    ]
    
    result = get_user_task_summary('user123')
    
    assert result['status_counts']['todo'] == 1
    assert result['status_counts']['in_progress'] == 1
    assert result['status_counts']['done'] == 1
    assert result['moved_count'] == 1
    assert result['total'] == 3


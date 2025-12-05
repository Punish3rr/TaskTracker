"""
Supabase client initialization and helper functions.
Uses service role key for admin operations.
"""
from supabase import create_client, Client
from app.core.config import settings


def get_supabase_client() -> Client:
    """
    Create and return a Supabase client using service role key.
    
    Returns:
        Client: Configured Supabase client instance
    """
    return create_client(settings.supabase_url, settings.supabase_service_role_key)


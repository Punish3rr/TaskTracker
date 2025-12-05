"""
FastAPI dependencies for authentication and user context.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from jose import JWTError, jwt
from app.core.config import settings
import requests


security = HTTPBearer()


async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """
    Validate JWT token from Supabase and extract user ID.
    
    Args:
        credentials: Bearer token from Authorization header
        
    Returns:
        str: User ID (UUID) from the token
        
    Raises:
        HTTPException: If token is invalid or missing user_id
    """
    token = credentials.credentials
    
    try:
        # Verify token with Supabase
        # For production, you should verify the JWT signature properly
        # This is a simplified version - in production, verify against Supabase's public key
        response = requests.get(
            f"{settings.supabase_url}/auth/v1/user",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )
        
        user_data = response.json()
        user_id = user_data.get("id")
        
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User ID not found in token"
            )
        
        return user_id
    except requests.RequestException:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Failed to validate token"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Authentication error: {str(e)}"
        )


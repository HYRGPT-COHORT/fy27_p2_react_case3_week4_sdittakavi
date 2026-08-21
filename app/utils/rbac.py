

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from sqlalchemy.orm import Session
from app.db.base import get_db
from app.models.user_model import User
from app.utils.jwt_handler import decode_access_token

# Points to your existing login endpoint
#oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/users/login")
http_bearer = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    db:    Session  = Depends(get_db)
) -> User:
    """
    Dependency → decodes JWT token → fetches user from DB.
    Use in any protected route:
        current_user: User = Depends(get_current_user)
    """
    token   = credentials.credentials   
    payload = decode_access_token(token)
    user_id = payload.get("sub")
    
    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User no longer exists"
        )
    return user


def require_role(*allowed_roles: str):
    """
    Reusable role-check dependency factory.

    Usage examples:
        Depends(require_role("admin"))
        Depends(require_role("admin", "support"))

    Will be used in Milestone 2 & 3 for Admin APIs.
    """
    def role_checker(
        current_user: User = Depends(get_current_user)
    ) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. "
                       f"Required: {list(allowed_roles)}, "
                       f"Your role: {current_user.role}"
            )
        return current_user
    return role_checker

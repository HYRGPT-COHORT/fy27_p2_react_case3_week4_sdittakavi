
from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, status
import os

# ── JWT Configuration ──────────────────────────────────────────────────────
SECRET_KEY = os.getenv("SECRET_KEY", "abc-shopping-secret-key-week3-change-in-prod")
ALGORITHM  = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def create_access_token(data: dict) -> str:
    """
    Create a signed JWT token.
    'data' should contain: sub (user_id), email, role
    Token expires in 60 minutes.
    """
    to_encode = data.copy()
    expire    = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict:
    """
    Decode and validate a JWT token.
    Returns the full payload dict.
    Raises 401 if token is invalid or expired.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token: user identity missing"
            )
        return payload

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token is invalid or has expired. Please login again.",
            headers={"WWW-Authenticate": "Bearer"},
        )

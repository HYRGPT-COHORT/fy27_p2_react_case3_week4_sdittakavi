# filename: errors.py

from fastapi import HTTPException

def not_found(entity: str):
    """Raise 404 — used when any DB record is missing."""
    raise HTTPException(
        status_code=404,
        detail=f"{entity} not found"
    )

def already_exists(entity: str):
    """Raise 400 — used when a duplicate record is detected."""
    raise HTTPException(
        status_code=400,
        detail=f"{entity} already exists"
    )

def bad_request(detail: str):
    """Raise 400 — used for any invalid business request."""
    raise HTTPException(
        status_code=400,
        detail=detail
    )

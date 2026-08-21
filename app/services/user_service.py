

from sqlalchemy.orm import Session
from app.repositories import user_repo
from app.utils.hashing import hash_password, verify_password
from app.utils.errors import not_found, already_exists, bad_request
from app.utils.jwt_handler import create_access_token   
  

def register_user(db: Session, name: str, email: str,
                  password: str, mobile: str,role: str = "customer"):
    """
    Register a new user.
    Rules:
      - Email must not already exist
      - Password is hashed before storing
      - Role defaults to 'customer'
    """
    existing = user_repo.get_user_by_email(db, email)
    if existing:
        already_exists("Email")                          # 400

    hashed = hash_password(password)
    return user_repo.create_user(db, name, email, hashed, mobile,role)


def login_user(db: Session, email: str, password: str):
    """
    Validate login credentials.
    Rules:
      - User must exist
      - Password must match hashed password
      - Returns token + role + user info
    """
    db_user = user_repo.get_user_by_email(db, email)
    if db_user is None:
        not_found("User")                                # 404

    if not verify_password(password, db_user.password):
        bad_request("Invalid credentials")              # 400

    # ── Build JWT payload ──────────────────────────────────
    token = create_access_token(data={
        "sub":   str(db_user.id),     # user id as string
        "email": db_user.email,
        "role":  db_user.role
    })    

    # return db_user
    # ── Return token + user info ───────────────────────────
    return {
        "access_token": token,
        "token_type":   "bearer",
        "role":         db_user.role,
        "user_id":      db_user.id,
        "name":         db_user.name
    }


def fetch_user(db: Session, user_id: int):
    """Fetch user by ID or raise 404."""
    user = user_repo.get_user_by_id(db, user_id)
    if user is None:
        not_found("User")                                # 404
    return user


def fetch_all_users(db: Session):
    """Fetch all users or raise 404."""
    users = user_repo.get_all_users(db)
    if not users:
        not_found("Users")                               # 404
    return users

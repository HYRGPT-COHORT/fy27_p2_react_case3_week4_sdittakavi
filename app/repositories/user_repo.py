

from sqlalchemy.orm import Session
from app.models import user_model


def get_user_by_id(db: Session, user_id: int):
    """Fetch a single user by ID."""
    return db.query(user_model.User).filter(
        user_model.User.id == user_id
    ).first()


def get_user_by_email(db: Session, email: str):
    """Fetch a single user by email — used for login and duplicate check."""
    return db.query(user_model.User).filter(
        user_model.User.email == email
    ).first()


def get_all_users(db: Session):
    """Fetch all users."""
    return db.query(user_model.User).all()


def create_user(db: Session, name: str, email: str,
                hashed_password: str, mobile: str,role: str = "customer"):
    """Insert a new user into the database."""
    new_user = user_model.User(
        name=name,
        email=email,
        password=hashed_password,
        mobile=mobile,
        role= role  #New week -3 
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

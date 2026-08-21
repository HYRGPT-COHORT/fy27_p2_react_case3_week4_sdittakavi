
from sqlalchemy.orm import Session
from app.models import category


def get_category_by_id(db: Session, category_id: int):
    """Fetch a single category by ID."""
    return db.query(category.Category).filter(
        category.Category.id == category_id
    ).first()


def get_category_by_name(db: Session, name: str):
    """Fetch a category by name — used for duplicate check."""
    return db.query(category.Category).filter(
        category.Category.category_name == name
    ).first()


def get_all_categories(db: Session):
    """Fetch all categories."""
    return db.query(category.Category).all()


def create_category(db: Session, category_name: str):
    """Insert a new category into the database."""
    new_category = category.Category(category_name=category_name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category


def update_category(db: Session, db_category: category.Category,
                    category_name: str):
    """Update a category's name."""
    db_category.category_name = category_name
    db.commit()
    db.refresh(db_category)
    return db_category


def delete_category(db: Session, db_category: category.Category):
    """Delete a category from the database."""
    db.delete(db_category)
    db.commit()

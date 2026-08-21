

from sqlalchemy.orm import Session
from app.models import order_model


def get_order_by_id(db: Session, order_id: int):
    """Fetch a single order by ID."""
    return db.query(order_model.Order).filter(
        order_model.Order.id == order_id
    ).first()


def get_orders_by_user(db: Session, user_id: int):
    """Fetch all orders placed by a user."""
    return db.query(order_model.Order).filter(
        order_model.Order.user_id == user_id
    ).all()

def get_all_orders(db: Session):
    """Fetch ALL orders — used by admin/support only."""
    return db.query(order_model.Order).all()

def create_order(db: Session, user_id: int, product_id: int,
                 quantity: int, total_price: float):
    """
    Create a new order object and stage it.
    NOTE: No commit here — service layer commits once after all orders.
    """
    new_order = order_model.Order(
        user_id=user_id,
        product_id=product_id,
        quantity=quantity,
        total_price=total_price
    )
    db.add(new_order)
    return new_order

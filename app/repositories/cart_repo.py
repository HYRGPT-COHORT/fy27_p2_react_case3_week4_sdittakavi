

from sqlalchemy.orm import Session
from app.models import cart_models


def get_cart_item_by_id(db: Session, cart_item_id: int):
    """Fetch a single cart item by its ID."""
    return db.query(cart_models.Cart).filter(
        cart_models.Cart.id == cart_item_id
    ).first()


def get_cart_by_user(db: Session, user_id: int):
    """Fetch all cart items for a given user."""
    return db.query(cart_models.Cart).filter(
        cart_models.Cart.user_id == user_id
    ).all()


def add_cart_item(db: Session, user_id: int,
                  product_id: int, quantity: int):
    """Insert a new cart item into the database."""
    new_item = cart_models.Cart(
        user_id=user_id,
        product_id=product_id,
        quantity=quantity
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


def update_cart_item(db: Session, cart_item: cart_models.Cart,
                     quantity: int):
    """Update quantity of an existing cart item."""
    cart_item.quantity = quantity
    db.commit()
    db.refresh(cart_item)
    return cart_item


def delete_cart_item(db: Session, cart_item: cart_models.Cart):
    """Delete a single cart item."""
    db.delete(cart_item)
    db.commit()


def delete_all_cart_items(db: Session, cart_items: list):
    """Delete all cart items — called after successful checkout."""
    for item in cart_items:
        db.delete(item)
    db.commit() # new for w3
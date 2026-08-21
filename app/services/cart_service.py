

from sqlalchemy.orm import Session
from app.repositories import cart_repo, product_repo
from app.utils.errors import not_found, bad_request


def add_to_cart(db: Session, user_id: int,
                product_id: int, quantity: int):
    """
    Add a product to the cart.
    Rules:
      - Product must exist
      - Sufficient stock must be available
    """
    product = product_repo.get_product_by_id(db, product_id)
    if product is None:
        not_found("Product")                             # 404

    if product.available_quantity < quantity:
        bad_request("Insufficient stock")               # 400

    return cart_repo.add_cart_item(db, user_id, product_id, quantity)


def fetch_cart(db: Session, user_id: int):
    """Fetch all cart items for a user or raise 404."""
    items = cart_repo.get_cart_by_user(db, user_id)
    if not items:
        not_found("Cart")                                # 404
    return items


def update_cart_item(db: Session, cart_item_id: int, quantity: int):
    """
    Update a cart item's quantity.
    Rules:
      - Cart item must exist
      - New quantity must not exceed available stock
    """
    cart_item = cart_repo.get_cart_item_by_id(db, cart_item_id)
    if cart_item is None:
        not_found("Cart item")                           # 404

    product = product_repo.get_product_by_id(db, cart_item.product_id)
    if product.available_quantity < quantity:
        bad_request("Insufficient stock")               # 400

    return cart_repo.update_cart_item(db, cart_item, quantity)


def remove_cart_item(db: Session, cart_item_id: int):
    """
    Remove a single item from the cart.
    Rules:
      - Cart item must exist
    """
    cart_item = cart_repo.get_cart_item_by_id(db, cart_item_id)
    if cart_item is None:
        not_found("Cart item")                           # 404

    cart_repo.delete_cart_item(db, cart_item)


def get_cart_summary(db: Session, user_id: int):
    """
    Calculate total items and total amount for a user's cart.
    Rules:
      - Cart must not be empty
    """
    cart_items = cart_repo.get_cart_by_user(db, user_id)
    if not cart_items:
        not_found("Cart")                                # 404

    product_ids = [item.product_id for item in cart_items]
    products = product_repo.get_all_products(db)
    product_map = {p.id: p for p in products
                   if p.id in product_ids}

    total_items = sum(item.quantity for item in cart_items)
    total_amount = sum(
        product_map[item.product_id].price * item.quantity
        for item in cart_items
        if item.product_id in product_map
    )
    return {
        "user_id": user_id,
        "total_items": total_items,
        "total_amount": round(total_amount, 2)
    }



from sqlalchemy.orm import Session
from app.repositories import order_repo, cart_repo, product_repo
from app.utils.errors import not_found, bad_request


def checkout(db: Session, user_id: int):
    """
    Process checkout for a user.

    PASS 1 → Validate ALL cart items (stock check) before touching anything.
    PASS 2 → Create orders, decrement stock, clear cart, single commit.

    Rules:
      - Cart must not be empty
      - Every product must exist
      - Every product must have sufficient stock
    """
    cart_items = cart_repo.get_cart_by_user(db, user_id)
    if not cart_items:
        #not_found("Cart")                                # 404
        bad_request("Cart is empty")

    # ── PASS 1: Validate ALL items before processing ──────────
    for item in cart_items:
        product = product_repo.get_product_by_id(db, item.product_id)

        if product is None:
            bad_request(
                f"Product ID {item.product_id} no longer exists"
            )                                            # 400

        if product.available_quantity < item.quantity:
            bad_request(
                f"'{product.product_name}' has insufficient stock"
            )                                            # 400

    # ── PASS 2: All valid — process everything safely ─────────
    orders = []
    for item in cart_items:
        product = product_repo.get_product_by_id(db, item.product_id)
        product.available_quantity -= item.quantity

        new_order = order_repo.create_order(
            db,
            user_id=item.user_id,
            product_id=item.product_id,
            quantity=item.quantity,
            total_price=product.price * item.quantity
        )
        orders.append(new_order)
        db.delete(item)

    db.commit()                                          

    for order in orders:
        db.refresh(order)

    return orders

# def fetch_all_orders(db: Session):
#     """Fetch ALL orders (support/admin only) or raise 404."""
#     orders = order_repo.get_all_orders(db)              
#     if not orders:
#         not_found("Orders")
#     return orders

def fetch_all_orders(db: Session):
    """Fetch ALL orders — admin/support only. Returns [] if none."""
    return order_repo.get_all_orders(db)           


# def fetch_orders(db: Session, user_id: int):
#     """Fetch all orders for a user or raise 404."""
#     orders = order_repo.get_orders_by_user(db, user_id)
#     if not orders:
#         not_found("Orders")                              # 404
#     return orders

def fetch_orders(db: Session, user_id: int):
    """Fetch all orders for a user. Returns [] if none exist."""
    return order_repo.get_orders_by_user(db, user_id) 


def fetch_order(db: Session, order_id: int):
    """Fetch a single order by ID or raise 404."""
    order = order_repo.get_order_by_id(db, order_id)
    if order is None:
        not_found("Order")                               # 404
    return order


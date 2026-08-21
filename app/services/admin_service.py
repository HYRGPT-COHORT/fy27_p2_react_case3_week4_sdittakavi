
from sqlalchemy.orm import Session
from app.repositories import product_repo, category_repo, order_repo
from app.utils.errors import not_found, already_exists, bad_request

# ══════════════════════════════════════════════════════════════════
# ADMIN PRODUCT OPERATIONS
# ══════════════════════════════════════════════════════════════════

def admin_create_product(db: Session, product_name: str, description: str,
                         category_id: int, price: float,
                         available_quantity: int,
                         product_url: str | None = None):
    """
    Admin creates a product.
    Rules:
      - price must be > 0
      - available_quantity must be >= 0
    """
    if price <= 0:
        bad_request("Price must be greater than 0")
    if available_quantity < 0:
        bad_request("Quantity cannot be negative")

    return product_repo.create_product(
        db, product_name, description,
        category_id, price, available_quantity, product_url
    )


def admin_update_product(db: Session, product_id: int,
                         product_name: str, description: str,
                         category_id: int, price: float,
                         available_quantity: int,
                         product_url: str | None = None):
    """
    Admin updates any product field.
    Rules:
      - Product must exist
      - price must be > 0
    """
    product = product_repo.get_product_by_id(db, product_id)
    if product is None:
        not_found("Product")

    if price <= 0:
        bad_request("Price must be greater than 0")

    return product_repo.update_product_fields(
        db, product, product_name, description,
        category_id, price, available_quantity, product_url
    )


def admin_deactivate_product(db: Session, product_id: int):
    """
    Soft-delete a product (sets is_active=False).
    WHY SOFT DELETE?
      - Order history references product IDs
      - Hard delete = broken foreign keys in orders table!
      - Soft delete = product hidden from customers, data preserved ✅
    """
    product = product_repo.get_product_by_id(db, product_id)
    if product is None:
        not_found("Product")

    if not product.is_active:
        bad_request("Product is already deactivated")

    return product_repo.deactivate_product(db, product)


def admin_get_all_products(db: Session):
    """Admin sees ALL products — active AND deactivated."""
    products = product_repo.get_all_products_admin(db)
    if not products:
        not_found("Products")
    return products


# ══════════════════════════════════════════════════════════════════
# ADMIN CATEGORY OPERATIONS
# ══════════════════════════════════════════════════════════════════

def admin_create_category(db: Session, category_name: str):
    """
    Admin creates a category.
    Rules:
      - Name must be unique (case-insensitive)
    """
    existing = category_repo.get_category_by_name(db, category_name)
    if existing:
        already_exists("Category")
    return category_repo.create_category(db, category_name)


def admin_update_category(db: Session, category_id: int, category_name: str):
    """
    Admin updates a category name.
    Rules:
      - Category must exist
    """
    db_category = category_repo.get_category_by_id(db, category_id)
    if db_category is None:
        not_found("Category")
    return category_repo.update_category(db, db_category, category_name)


# ══════════════════════════════════════════════════════════════════
# ADMIN ORDER OPERATIONS
# ══════════════════════════════════════════════════════════════════

def admin_get_all_orders(db: Session):
    """
    Admin/Support views all orders.
    Used for: troubleshooting, reporting, ops visibility.
    """
    orders = order_repo.get_all_orders(db)
    if not orders:
        not_found("Orders")
    return orders

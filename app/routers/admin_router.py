

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import product_schema, category_schema, order_schema
from app.services import admin_service
from app.db.base import get_db
from app.utils.rbac import require_role
from app.models.user_model import User

# ── All routes under /api/admin prefix ────────────────────────────────────
adminapi = APIRouter(prefix="/api/admin", tags=["Admin"])

# ══════════════════════════════════════════════════════════════════
# PRODUCT ADMIN ROUTES
# ══════════════════════════════════════════════════════════════════

@adminapi.post("/products",
               response_model=product_schema.ProductResponse,
               status_code=201)
def create_product(
    request: product_schema.Product,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    """Create a new product. Admin only."""
    return admin_service.admin_create_product(
        db, request.product_name, request.description,
        request.category_id, request.price,
        request.available_quantity,
        str(request.product_url) if request.product_url else None
    )


@adminapi.put("/products/{product_id}",
              response_model=product_schema.ProductResponse)
def update_product(
    product_id: int,
    request: product_schema.Product,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    """Update any product field. Admin only."""
    return admin_service.admin_update_product(
        db, product_id, request.product_name, request.description,
        request.category_id, request.price, request.available_quantity,
        str(request.product_url) if request.product_url else None
    )


@adminapi.delete("/products/{product_id}",
                 status_code=200)
def deactivate_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    """
    Soft-deactivate a product (is_active=False).
    Product is hidden from customers but data is preserved.
    WHY NOT HARD DELETE? → Orders reference product IDs.
    Hard delete = broken foreign keys. Soft delete = safe. 
    """
    admin_service.admin_deactivate_product(db, product_id)
    return {"message": "Product deactivated successfully"}


@adminapi.get("/products",
              response_model=list[product_schema.ProductResponse])
def get_all_products_admin(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    """View ALL products including deactivated. Admin only."""
    return admin_service.admin_get_all_products(db)


# ══════════════════════════════════════════════════════════════════
# CATEGORY ADMIN ROUTES
# ══════════════════════════════════════════════════════════════════

@adminapi.post("/categories",
               response_model=category_schema.CategoryResponse,
               status_code=201)
def create_category(
    request: category_schema.Category,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    """Create a new category. Admin only."""
    return admin_service.admin_create_category(db, request.category_name)


@adminapi.put("/categories/{category_id}",
              response_model=category_schema.CategoryResponse)
def update_category(
    category_id: int,
    request: category_schema.Category,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    """Update a category name. Admin only."""
    return admin_service.admin_update_category(
        db, category_id, request.category_name
    )


# ══════════════════════════════════════════════════════════════════
# ORDER ADMIN ROUTES
# ══════════════════════════════════════════════════════════════════

@adminapi.get("/orders",
              response_model=list[order_schema.orderResponse])
def get_all_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin", "support"))  #  admin + support
):
    """
    View ALL orders across all users.
    Admin → full access.
    Support → read-only for troubleshooting.
    """
    return admin_service.admin_get_all_orders(db)

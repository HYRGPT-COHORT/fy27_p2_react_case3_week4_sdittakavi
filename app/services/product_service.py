
from sqlalchemy.orm import Session
from app.repositories import product_repo
from app.utils.errors import not_found, bad_request


def add_product(db: Session, product_name: str, description: str,
                category_id: int, price: float, available_quantity: int):
    """Create and store a new product."""
    return product_repo.create_product(
        db, product_name, description,
        category_id, price, available_quantity
    )


def fetch_all_products(db: Session):
    """Fetch all products or raise 404."""
    products = product_repo.get_all_products(db)
    if not products:
        not_found("Products")                            # 404
    return products


def fetch_product(db: Session, product_id: int):
    """Fetch a single product or raise 404."""
    product = product_repo.get_product_by_id(db, product_id)
    if product is None:
        not_found("Product")                             # 404
    return product


def search_products(db: Session, name: str = None,
                    category_id: int = None):
    """
    Search products.
    Rules:
      - At least one filter must be provided
    """
    if not name and not category_id:
        bad_request(                                     # 400
            "Provide at least one filter: name or category"
        )

    products = product_repo.search_products(db, name, category_id)
    if not products:
        not_found("Products")                            # 404
    return products



def update_product(db, product_id, product_name, description,
                   category_id, price, available_quantity):
    product = product_repo.get_product_by_id(db, product_id)
    if product is None:
        not_found("Product")
    product.product_name     = product_name
    product.description      = description
    product.category_id      = category_id
    product.price            = price
    product.available_quantity = available_quantity
    db.commit()
    db.refresh(product)
    return product

def delete_product(db, product_id):
    product = product_repo.get_product_by_id(db, product_id)
    if product is None:
        not_found("Product")
    db.delete(product)
    db.commit()

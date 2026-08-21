
 
from sqlalchemy.orm import Session
from app.models import product_model


def get_product_by_id(db: Session, product_id: int):
    """Fetch a single product by ID."""
    return db.query(product_model.Product).filter(
        product_model.Product.id == product_id
    ).first()


def get_all_products(db: Session):
    """Fetch all products."""
    return db.query(product_model.Product).filter(
        product_model.Product.is_active == True              # ← filters inactive 
    ).all()

def get_all_products_admin(db: Session):
    """Admin sees ALL products including deactivated ones."""
    return db.query(product_model.Product).all()  


def search_products(db: Session, name: str = None, category_id: int = None):
    """Search products by name (case-insensitive) and/or category ID."""
    query = db.query(product_model.Product)
    if name:
        query = query.filter(
            product_model.Product.product_name.ilike(f"%{name}%")
        )
    if category_id:
        query = query.filter(
            product_model.Product.category_id == category_id
        )
    return query.all()


def create_product(db: Session, product_name: str, description: str,
                   category_id: int, price: float, available_quantity: int, product_url: str | None = None):
    """Insert a new product into the database."""
    new_product = product_model.Product(
        product_name=product_name,
        description=description,
        category_id=category_id,
        price=price,
        available_quantity=available_quantity,
        is_active=True   
    )   
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def deactivate_product(db: Session, product: product_model.Product):
    """Soft delete — sets is_active=False. Data preserved in DB."""
    product.is_active = False                                # ← NEW 
    db.commit()
    db.refresh(product)
    return product

def decrement_product_quantity(db: Session,
                                product: product_model.Product,
                                quantity: int):
    """Reduce a product's available quantity by given amount."""
    product.available_quantity -= quantity
    db.commit()
    db.refresh(product)
    return product

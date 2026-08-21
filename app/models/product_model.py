from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(100),unique=True,nullable=False)
    description=Column(String(100))
    category_id=Column(Integer,ForeignKey("categories.id"),nullable=False)
    price = Column(Integer,nullable=False)
    available_quantity = Column(Integer,nullable=False)
    product_url = Column(String(250),nullable=True)

    is_active          = Column(Boolean, default=True, nullable=False)

    category = relationship("Category",back_populates="products")
    cart=relationship("Cart",back_populates="product_")
    orderss=relationship("Order",back_populates="products")
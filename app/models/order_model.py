from sqlalchemy import Column, Integer,ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer,primary_key=True,index=True)
    user_id =Column(Integer,ForeignKey("users.id"),nullable=False)
    product_id = Column(Integer,ForeignKey("products.id"),nullable=False)
    quantity = Column(Integer,nullable=False)
    total_price = Column(Integer,nullable=False)

    users = relationship("User",back_populates="orders")
    products = relationship("Product",back_populates="orderss") 
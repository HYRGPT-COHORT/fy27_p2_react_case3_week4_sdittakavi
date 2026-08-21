from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100),nullable=False)
    email = Column(String(50),unique=True,nullable=False,index=True)
    password = Column(String(255),nullable=False)
    mobile = Column(String(10),nullable=False)
    role  = Column(String, default="customer", nullable=False)  # NEW for week-3

    cart_=relationship("Cart",back_populates="user_")

    orders=relationship("Order",back_populates="users")
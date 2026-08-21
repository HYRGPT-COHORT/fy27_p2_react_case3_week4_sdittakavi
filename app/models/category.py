from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True,index=True)
    category_name = Column(String(100),unique=True,nullable=False)

    products = relationship("Product",back_populates="category")

     
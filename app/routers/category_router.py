from fastapi import APIRouter, Depends, HTTPException
from app.schemas import category_schema
from app.models import category
from app.db.base import get_db


from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session

categoryapi = APIRouter()

@categoryapi.post("/api/categories",tags=["category"])
def add_category(request:category_schema.Category,db:Session=Depends(get_db)):
    db_categories  = db.query(category.Category).filter(category.Category.category_name == request.category_name).first()

    if db_categories is not None:
        raise HTTPException(status_code=400,detail="category alredy exists")

    new_category = category.Category(category_name=request.category_name)

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category



@categoryapi.get("/api/categories",response_model=list[category_schema.CategoryResponse],tags=["category"])
def get_category(db:Session=Depends(get_db)):
    categories = db.query(category.Category).all()
    return categories
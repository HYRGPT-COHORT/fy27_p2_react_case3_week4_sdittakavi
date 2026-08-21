from fastapi import APIRouter, Depends, HTTPException
from app.schemas import category_schema
# from app.models import category
from app.services import category_service
from app.db.base import get_db
from app.utils.rbac import get_current_user, require_role   # NEW 
from app.models.user_model import User                       # NEW 
from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session

categoryapi = APIRouter()

# @categoryapi.post("/api/categories",tags=["category"])
# def add_category(request:category_schema.Category,db:Session=Depends(get_db)):
#     db_categories  = db.query(category.Category).filter(category.Category.category_name == request.category_name).first()

#     if db_categories is not None:
#         raise HTTPException(status_code=400,detail="category alredy exists")

#     new_category = category.Category(category_name=request.category_name)

#     db.add(new_category)
#     db.commit()
#     db.refresh(new_category)

#     return new_category
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

@categoryapi.post(
    '/api/categories',
    response_model=category_schema.CategoryResponse,
    status_code=201,
    tags=['Category']
)
def add_category(request: category_schema.Category,
                 db: Session = Depends(get_db),
                 current_user: User = Depends(require_role("admin")) ):
    return category_service.add_category(db, request.category_name)


@categoryapi.get(
    '/api/categories',
    response_model=list[category_schema.CategoryResponse],
    tags=['Category']
)
def get_all_categories(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)           #  any logged-in user
):
    return category_service.fetch_all_categories(db)


# @categoryapi.get("/api/categories",response_model=list[category_schema.CategoryResponse],tags=["category"])
# def get_category(db:Session=Depends(get_db)):
#     categories = db.query(category.Category).all()
#     return categories
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
@categoryapi.get(
    '/api/categories/{category_id}',
    response_model=category_schema.CategoryResponse,
    tags=['Category']
)
def get_category(category_id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return category_service.fetch_category(db, category_id)


# ── NEW ✅ DELETE Category → Admin only ────────────────────────────────────
@categoryapi.delete(
    '/api/categories/{category_id}',
    status_code=204,
    tags=['Category']
)
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    category_service.delete_category(db, category_id)
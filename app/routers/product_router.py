from fastapi import FastAPI,HTTPException,APIRouter
from app.schemas import product_schema
from app.services import product_service
# from app.models import product_model
from app.db.base import get_db
from app.utils.rbac import get_current_user, require_role   # NEW
from app.models.user_model import User                       # NEW   
from typing import Optional



from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session

productapi = APIRouter()

# #reg some produts
# @productapi.post('/api/products',response_model=product_schema.ProductResponse,status_code=201,tags=['Products'])
# def add_product(request:product_schema.Product,db:Session=Depends(get_db)):

#     new_product=product_model.Product(product_name=request.product_name,description=request.description,category_id=request.category_id,price=request.price,available_quantity=request.available_quantity)
#     db.add(new_product)
#     db.commit()
#     db.refresh(new_product)
#     return new_product
@productapi.post(
    '/api/products',
    response_model=product_schema.ProductResponse,
    status_code=201,
    tags=['Products']
)
def add_product(request: product_schema.Product,
                db: Session = Depends(get_db),
                current_user: User = Depends(require_role("admin")) ):
    return product_service.add_product(
        db, request.product_name, request.description,
        request.category_id, request.price,
        request.available_quantity
    )



# #Get all the products 
# @productapi.get("/api/products",response_model=list[product_schema.ProductResponse],tags=["Products"])
# def get_all_products(db:Session=Depends(get_db)):
#     return db.query(product_model.Product).all()

@productapi.get(
    '/api/products',
    response_model=list[product_schema.ProductResponse],
    tags=['Products']
)
def get_all_products(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return product_service.fetch_all_products(db)



# #search product name or category 
# #query parameter
# @productapi.get('/api/products/search',tags=["Products"])
# def search_product(name:str = None,category:int = None,db:Session=Depends(get_db)):
#     p_query = db.query(product_model.Product)
#     if name:
#         p_query = p_query.filter(product_model.Product.product_name.ilike(f"%{name}%"))
#     if category:
#         p_query = p_query.filter(product_model.Product.category_id == category)

#     produts = p_query.all()

#     if not produts:
#         raise HTTPException(status_code=404,detail="No produts found :(")

#     return produts

@productapi.get(
    '/api/products/search',
    response_model=list[product_schema.ProductResponse],
    tags=['Products']
)
def search_product(
    name: Optional[str] = None,
    category: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  
):
    return product_service.search_products(db, name, category)

#Get the product by ID
# @productapi.get('/api/products/{id}',response_model=product_schema.ProductResponse,tags=["Products"])
# def get_product(id:int,db:Session=Depends(get_db)):
#     db_product = db.query(product_model.Product).filter(product_model.Product.id==id).first()

#     if db_product is None:
#         raise HTTPException(status_code=404,detail="Product not founD")

#     return db_product

@productapi.get(
    '/api/products/{product_id}',
    response_model=product_schema.ProductResponse,
    tags=['Products']
)
def get_product(product_id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return product_service.fetch_product(db, product_id)


 # ── NEW  UPDATE Product → Admin only ─────────────────────────────────────
@productapi.put(
    '/api/products/{product_id}',
    response_model=product_schema.ProductResponse,
    tags=['Products']
)
def update_product(
    product_id: int,
    request: product_schema.Product,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    return product_service.update_product(
        db, product_id, request.product_name, request.description,
        request.category_id, request.price, request.available_quantity
    )


# ── NEW DELETE Product → Admin only ─────────────────────────────────────
@productapi.delete(
    '/api/products/{product_id}',
    status_code=204,
    tags=['Products']
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))      #  admin only
):
    product_service.delete_product(db, product_id)
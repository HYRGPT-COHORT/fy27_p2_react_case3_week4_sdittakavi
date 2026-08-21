from fastapi import FastAPI,HTTPException,APIRouter

from app.schemas import order_schema
# from app.models import order_model,cart_models,product_model
from app.services import order_service

from app.db.base import get_db

from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session

from app.utils.rbac import get_current_user,require_role  #new w-3
from app.models.user_model import User #new w-3

orderapi = APIRouter()

# @orderapi.post('/api/orders/checkout',response_model=list[order_schema.orderResponse],status_code=201,  tags=["Orders"])
# def checkout(req:order_schema.Order,db:Session=Depends(get_db)):
#     cart_items=db.query(cart_models.Cart).filter(cart_models.Cart.user_id == req.user_id).all()
#     if not cart_items:
#         raise HTTPException(
#             status_code=404,
#             detail="Cart is empty"
#         )
#     # orders = []

#     for item in cart_items:
#         product = db.query(product_model.Product).filter(product_model.Product.id == item.product_id).first()
#         if product is None:
#             raise HTTPException(
#                 status_code=400,
#                 detail=f"Product ID {item.product_id} no longer exists"
#             )
        
#         if product.available_quantity < item.quantity:
#             raise HTTPException(
#                 status_code=400,
#                 detail=f"{product.product_name} is out of stock"
#             )
        
#     orders = []

#     for item in cart_items:
#         product = db.query(product_model.Product).filter(
#             product_model.Product.id == item.product_id
#         ).first()

#         product.available_quantity -= item.quantity

#         new_order=order_model.Order(
#             user_id=item.user_id,
#             product_id = item.product_id,
#             quantity=item.quantity,
#             total_price = product.price * item.quantity
#         )
#         db.add(new_order)
#         orders.append(new_order)
#         db.delete(item)
#         # db.commit()
#     db.commit()
#         # for order in orders:
#         #     db.refresh(order)
            
#         # return orders
#     for order in orders:
#         db.refresh(order)
#     return orders

@orderapi.post(
    '/api/orders/checkout',
    response_model=list[order_schema.orderResponse],
    status_code=201,
    tags=['Orders']
)
async def checkout(
             db: Session = Depends(get_db),
             current_user: User    = Depends(require_role("customer", "admin") )
             ):
    return order_service.checkout(db, current_user.id)


# @orderapi.get('/api/orders/{user_id}',response_model=list[order_schema.orderResponse],tags=["Orders"])
# def get_order_history(user_id:int,db:Session=Depends(get_db)):
#     orders = db.query(order_model.Order).filter(order_model.Order.user_id == user_id).all()
#     if not orders:
#         raise HTTPException(
#             status_code=404,
#             detail="No orders found"
#         )
#     return orders

# @orderapi.get(
#     '/api/orders/all',
#     response_model=list[order_schema.orderResponse],
#     tags=['Orders']
# )   
# def get_all_orders(
#     db: Session = Depends(get_db),
#     current_user: User = Depends(require_role("support", "admin"))  #  support + admin only
# ):
#     return order_service.fetch_all_orders(db)

@orderapi.get(
    '/api/orders/user/{user_id}',
    response_model=list[order_schema.orderResponse],
    tags=['Orders']
)
def get_user_orders(user_id: int, db: Session = Depends(get_db),current_user: User    = Depends(require_role("customer", "support", "admin"))):
    return order_service.fetch_orders(db, user_id)

#:::::::::::new one ::::::::::::::
# ── NEW ✅ GET ALL ORDERS → Support + Admin only ───────────────────────────


# @orderapi.get(
#     '/api/orders/user/{user_id}',
#     response_model=list[order_schema.orderResponse],
#     tags=['Orders']
# )
# def get_user_orders(
#     user_id: int,
#     db: Session = Depends(get_db),
#     current_user: User = Depends(require_role("customer", "support", "admin"))  # 🔐 all roles
# ):
#     return order_service.fetch_orders(db, user_id)
#::::::::::::::::::::new one::::::::::::::::

# @orderapi.get('/api/orders/details/{order_id}',response_model=order_schema.orderResponse,tags=["Orders"])
# def get_order_details(order_id:int,db:Session=Depends(get_db)):
#     order = db.query(order_model.Order).filter(order_model.Order.id == order_id).first()

#     if order is None:
#         raise HTTPException(
#             status_code=404,
#             detail="order not found"
#         )
#     return order

@orderapi.get(
    '/api/orders/{order_id}',
    response_model=order_schema.orderResponse,
    tags=['Orders']
)
def get_order(order_id: int, db: Session = Depends(get_db),current_user: User    = Depends(require_role("customer", "support", "admin"))):
    return order_service.fetch_order(db, order_id)
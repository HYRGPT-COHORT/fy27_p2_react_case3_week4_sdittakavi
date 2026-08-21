from fastapi import HTTPException,APIRouter
from app.schemas import cart_schema
# from app.models import cart_models,product_model
from app.services import cart_service
from app.db.base import get_db
from app.schemas.cart_schema import CartUpdate 
from app.utils.rbac import get_current_user,require_role #new w-3
from app.models.user_model import User #new w-3


from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session # used to communicate with db

cartapi = APIRouter()

# #add products in the cart 
# @cartapi.post('/api/cart/add',tags=['Cart'])
# def add(request:cart_schema.Cart,db:Session=Depends(get_db)):
#     db_p = db.query(product_model.Product).filter(product_model.Product.id==request.product_id).first()

#     if db_p is None:
#         raise HTTPException(
#             status_code=404,
#             detail="product Not found"
#         )
#     if db_p.available_quantity < request.quantity:
#         raise HTTPException(
#             status_code=400,
#             detail="Insufficient Stock :("
#         )
#     new_cart = cart_models.Cart(
#         user_id = request.user_id,
#         product_id= request.product_id,
#         quantity=request.quantity
#     )

#     db.add(new_cart)
#     db.commit()
#     db.refresh(new_cart)

#     return new_cart

@cartapi.post(
    '/api/cart/add',
    response_model=cart_schema.CartResponse,
    status_code=201,
    tags=['Cart']
)
def add_to_cart(request: cart_schema.Cart,
                db: Session = Depends(get_db),
                current_user: User = Depends(require_role("customer")) ): #current user w-3
    return cart_service.add_to_cart(
        db, current_user.id,
        #request.user_id,   
        request.product_id, request.quantity
    )

#summary MUST be above /{user_id}
@cartapi.get(
    '/api/cart/{user_id}/summary',
    tags=['Cart']
)
def cart_summary(user_id: int,
                db: Session = Depends(get_db),
                ccurrent_user: User = Depends(require_role("customer", "support", "admin"))): #current user w-3
    return cart_service.get_cart_summary(db, user_id)

# #Get cart items
# @cartapi.get('/api/cart/{user_id}',response_model=list[cart_schema.CartResponse],tags=["Cart"])
# def get_cart(user_id:int,db:Session=Depends(get_db)):
#     return db.query(cart_models.Cart).filter(cart_models.Cart.user_id==user_id).all()

@cartapi.get(
    '/api/cart/{user_id}',
    response_model=list[cart_schema.CartResponse],
    tags=['Cart']
)
def get_cart(user_id: int,
 db: Session = Depends(get_db),current_user: User = Depends(require_role("customer", "support", "admin"))   # 🔐 JWT protected
             ):
    return cart_service.fetch_cart(db, user_id)

# #update Cart items
# @cartapi.put('/api/cart/update/{cart_item_id}',response_model=cart_schema.CartResponse,tags=["Cart"])
# def update_cart(cart_item_id:int,req:cart_schema.Cart,db:Session=Depends(get_db)):
#     db_c = db.query(cart_models.Cart).filter(cart_models.Cart.id == cart_item_id).first()

#     if db_c is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Cart item not found"
#         )
#     db_p = db.query(product_model.Product).filter(product_model.Product.id == db_c.product_id).first()

#     if db_p.available_quantity < req.quantity:
#         raise HTTPException(
#             status_code=400,
#             detail="Insufficent stock"
#         )
#     db_c.quantity = req.quantity
#     db.commit()
#     db.refresh(db_c)
#     return db_c

@cartapi.put(
    '/api/cart/update/{cart_item_id}',
    response_model=cart_schema.CartResponse,
    tags=['Cart']
)
def update_cart_item(cart_item_id: int,
                     request: CartUpdate,
                     db: Session = Depends(get_db),
                     current_user: User = Depends(require_role("customer"))
                     ):
    return cart_service.update_cart_item(
        db, cart_item_id, request.quantity
    )

# #Remove product from cart
# @cartapi.delete('/api/cart/remove/{cart_item_id}',tags=["Cart"])
# def remove_c(cart_item_id:int,db:Session=Depends(get_db)):
#     db_c = db.query(cart_models.Cart).filter(cart_models.Cart.id == cart_item_id).first()
#     if db_c is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Cart item not found"
#         )
#     db.delete(db_c)
#     db.commit()

#     return {"message":"Item removed from cart"}

@cartapi.delete(
    '/api/cart/remove/{cart_item_id}',
    status_code=204,
    tags=['Cart']
)
def remove_cart_item(cart_item_id: int,
                     db: Session = Depends(get_db),
                     current_user: User = Depends(require_role("customer")) 
                     ):
    cart_service.remove_cart_item(db, cart_item_id)


# #cart Summary
# @cartapi.get('/api/cart/{user_id}/summary',tags=["Cart"])
# def car_summary(user_id:int,db:Session=Depends(get_db)):
#     c_i = db.query(cart_models.Cart).filter(cart_models.Cart.user_id == user_id).all()
#     total_i = sum(item.quantity for item in c_i) #-----
#     total_amount = 0

#     for item in c_i:
#         db_product =  db.query(product_model.Product).filter(product_model.Product.id==item.product_id).first()
#         if db_product:
#             total_amount += db_product.price * item.quantity

#     return {
#         "total items":total_i,
#         "total amount":total_amount
#     }
## summary MUST be above /{user_id}
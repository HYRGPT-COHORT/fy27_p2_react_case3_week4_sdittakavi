from fastapi import FastAPI,HTTPException,APIRouter
from app.schemas import user_schema
# from app.models import user_model
from app.db.base import get_db
from app.services import user_service
from app.utils.rbac import get_current_user        # NEW W-3
from app.models.user_model import User             # NEW W-3

from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session # used to communicate with db


userapi = APIRouter()

# @userapi.post('/api/users/register',response_model=user_schema.UserResponse,status_code=201,tags=['User'])
# def register(request:user_schema.User,db:Session=Depends(get_db)):

#     new_user=user_model.User(name=request.name,email=request.email,password=request.password,mobile=request.mobile)
#     existing = db.query(user_model.User).filter(
#         user_model.User.email == request.email    # ← check first
#     ).first()

#     if existing:
#         raise HTTPException(
#             status_code=400,
#             detail="Email already registered"    # ← block duplicate
#         )
    
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     # return request
#     return new_user
# ::::::::::::::::::::::::::::::::::::::::
@userapi.post(
    '/api/users/register',
    response_model=user_schema.UserResponse,
    status_code=201,
    tags=['Users']
)
def register(request: user_schema.User, db: Session = Depends(get_db)):
    return user_service.register_user(
        db, request.name, request.email,
        request.password, request.mobile,
        request.role or "customer"   # NEW
    )
 

# @userapi.post('/api/users/login',response_model=user_schema.UserResponse,tags=['User'])
# def login(request:user_schema.userLogin,db:Session=Depends(get_db)):
#     db_users = db.query(user_model.User).filter(user_model.User.email==request.email).first()

#     if db_users is None:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )

#     if db_users.password != request.password:
#             raise HTTPException(
#                 status_code=401,
#                 detail="invalid Password"
#             )
#     return db_users
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::

@userapi.post(
    '/api/users/login',
    response_model=user_schema.TokenResponse, #new W-3
    tags=['Users']
)
def login(request: user_schema.userLogin, db: Session = Depends(get_db)):
    return user_service.login_user(db, request.email, request.password)


# ── NEW  Protected Route → Get My Profile ────────────────────────────────
@userapi.get(
    '/api/users/me',
    response_model=user_schema.UserResponse,
    tags=['Users']
)
def get_my_profile(
    current_user: User = Depends(get_current_user)  #  JWT protected
):
    """
    Get logged-in user's profile.
    Requires: Bearer token in Authorization header.
    """
    return current_user
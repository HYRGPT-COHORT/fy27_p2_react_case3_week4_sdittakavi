from fastapi import FastAPI,HTTPException,APIRouter
from app.schemas import user_schema
from app.models import user_model
from app.db.base import get_db


from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session # used to communicate with db


userapi = APIRouter()

@userapi.post('/api/users/register',tags=['User'])
def register(request:user_schema.User,db:Session=Depends(get_db)):

    new_user=user_model.User(name=request.name,email=request.email,password=request.password,mobile=request.mobile)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    # return request
    return new_user

@userapi.post('/api/users/login',response_model=user_schema.UserResponse,tags=['User'])
def login(request:user_schema.userLogin,db:Session=Depends(get_db)):
    db_users = db.query(user_model.User).filter(user_model.User.email==request.email).first()

    if db_users is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if db_users.password != request.password:
            raise HTTPException(
                status_code=401,
                detail="invalid Password"
            )
    return db_users

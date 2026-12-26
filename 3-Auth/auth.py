from fastapi import APIRouter,Depends,HTTPException
from database import get_db
from schems import UserLoginSchema,UserRegisterSchema
from sqlalchemy.orm import Session
from sqlalchemy import select
from models import User

router = APIRouter(
    prefix="/auth",
    tags=["login api's"]
)

@router.post("/register")
def register(user : UserRegisterSchema ,db : Session = Depends(get_db)):
    
    query = select(User).where(User.email == user.email)
    
    exsisting_user = db.execute(query).scalar_one_or_none()
    
    if exsisting_user :
        raise HTTPException(
            status_code =409,#conflicting content,
            detail = "user already exsits"
        )
    else:
        new_user = User(
            name = user.name,
            email = user.email,
            password = user.password
        )
        db.add(new_user)
        db.commit()
        
    return "registered successful...."


@router.post("/login")
def login(user : UserLoginSchema ,db : Session = Depends(get_db)):
    
    #find email
    query = select(User).where(User.email == user.email)
    exsisting_user = db.execute(query).scalar_one_or_none()
    
    if not exsisting_user:
        raise HTTPException(
            status_code=404,#emial not found
            detail="email not found"
        )
    else:
        
        if exsisting_user.password == user.password :
            return "login successful"
        else:
            return "password not match"
        
    
    


from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse
from schemas.schema import User
from session.db_session import get_session
from models.db_models import Users
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
import bcrypt
import uuid
import logging
from security.security import encode_token, get_curr_user
from config.config import JWT_SECRET, JWT_ALGO

user_router = APIRouter()

@user_router.post("/register")
def register_user(user: User, db:Session = Depends(get_session)):
    try:
        # get user from db
        get_user = db.query(Users).filter(Users.email == user.email).first()
        if get_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exist")
        # hash password
        hash_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        user_id = uuid.uuid4()
        result = Users(user_id=user_id, email=user.email, password=hash_password, role="GUEST")
        db.add(result)
        db.commit()
        return JSONResponse(status_code=status.HTTP_201_CREATED, content= {
            "response": "created"
        })
    except OperationalError:
        logging.error("couldnt connect to db")
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="couldnt connect to db")
    except HTTPException:
        raise
    except Exception:
        logging.error("Internal error")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal error")

@user_router.post("/login")
def login_user(user: User, db: Session = Depends(get_session)):
    try:
        # get user
        get_user = db.query(Users).filter(Users.email == user.email).first()
        if not get_user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User details not found")
        check_password = bcrypt.checkpw(user.password.encode('utf-8'), get_user.password.encode('utf-8'))
        if not check_password:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials")
        # call jwt here
        token = encode_token(get_user.user_id, JWT_SECRET, JWT_ALGO, get_user.role)
        return JSONResponse(status_code=status.HTTP_200_OK, content={
            "access_token": token,
            "token_type": "Bearer"
        })
    except OperationalError:
        logging.error("couldnt connect to db")
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="couldnt connect to db")
    except HTTPException:
        raise
    except Exception:
        logging.error("Internal error")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal error")


    
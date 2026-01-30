from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import security
from app.core.config import settings
from app.core.deps import get_db, get_current_user
from app.services import otp_service
from app.schemas.user import UserCreate

router = APIRouter()

@router.post("/login-password", response_model=schemas.token.Token)
def login_access_token(
    db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    user = crud.user.authenticate(
        db, phone=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect phone or password")
    elif not crud.user.is_active(user):
        raise HTTPException(status_code=400, detail="Inactive user")
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "refresh_token": security.create_refresh_token(user.id),
        "token_type": "bearer",
    }

@router.post("/request-otp")
def request_otp(
    phone: str,
    db: Session = Depends(get_db),
) -> Any:
    """
    Request OTP for login/registration
    """
    otp_code = otp_service.request_otp(db, phone)
    # In real world, send SMS here.
    # For demo, returning it in response (or log it).
    return {"message": "OTP sent", "debug_otp": otp_code}

@router.post("/verify-otp", response_model=schemas.token.Token)
def verify_otp(
    phone: str,
    otp: str,
    db: Session = Depends(get_db),
) -> Any:
    """
    Verify OTP and return token. Auto-create user if not exists.
    """
    if not otp_service.verify_otp(db, phone, otp):
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    
    user = crud.user.get_by_phone(db, phone=phone)
    if not user:
        # Auto-create user
        user_in = UserCreate(phone=phone)
        user = crud.user.create(db, obj_in=user_in)
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "refresh_token": security.create_refresh_token(user.id),
        "token_type": "bearer",
    }

@router.post("/register", response_model=schemas.user.User)
def register_user(
    *,
    db: Session = Depends(get_db),
    user_in: UserCreate,
) -> Any:
    """
    Register a new user with password (optional flow)
    """
    user = crud.user.get_by_phone(db, phone=user_in.phone)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this phone already exists in the system",
        )
    user = crud.user.create(db, obj_in=user_in)
    return user

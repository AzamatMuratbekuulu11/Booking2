from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import UserProfile
from hotel_app.database.schema import UserProfileOutSchema, UserProfileCreateSchema, UserProfileLoginSchema
from sqlalchemy.orm import Session
from typing import List, Optional
from passlib.context import CryptContext
from jose import jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from hotel_app.config import (ALGORITHM, SECRET_KEYS, ACCESS_TOKEN_LIFETIME,
                              REFRESH_TOKEN_LIFETIME)
from datetime import timedelta, datetime

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')

auth_router = APIRouter(prefix='/auth', tags=['Auth'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta if expires_delta else timedelta(minutes=ACCESS_TOKEN_LIFETIME)
    to_encode.update({'exp': expire})
    return jwt.encode(to_encode, SECRET_KEYS, algorithm=ALGORITHM)


def create_refresh_token(data: dict):
    return create_access_token(data, expires_delta=timedelta(days=REFRESH_TOKEN_LIFETIME))


@auth_router.post('/register', response_model=dict)
async def register(userprofile: UserProfileCreateSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.username == userprofile.username).first()
    email_db = db.query(UserProfile).filter(UserProfile.email == userprofile.email).first()
    if user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday adam bar')
    elif email_db:
        raise HTTPException(status_code=400, detail='userprofile bar')
    hash_password = get_password_hash(userprofile.password)
    new_userprofile_db = UserProfile(
        country_id=userprofile.country_id,
        first_name=userprofile.first_name,
        last_name=userprofile.last_name,
        username=userprofile.username,
        email=userprofile.email,
        age=userprofile.age,
        phone_number=userprofile.phone_number,
        role=userprofile.role,
        created_date=userprofile.created_date,
        password=hash_password
    )

    db.add(new_userprofile_db)
    db.commit()
    db.refresh(new_userprofile_db)
    return {'message': 'Registered'}


@auth_router.post('/login')
async def login(form_data: OAuth2PasswordRequestForm, db: Session = Depends(get_db)):
    userprofile = db.query(UserProfile).filter(UserProfile.username == form_data.username).first()
    if not userprofile or not verify_password(form_data.password, userprofile.password):
        raise HTTPException(status_code=401, detail='mynday tuura emes')

    access_token = create_access_token({'sub': userprofile.username})
    refresh_token = create_refresh_token({'sub': userprofile.username})

    return {'access_token': access_token, 'refresh_token': refresh_token, 'token_type':}
from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import UserProfile
from hotel_app.database.schema import UserProfileCreateSchema, UserProfileOutSchema
from sqlalchemy.orm import Session
from typing import List


userprofile_router = APIRouter(prefix='/userprofile', tags=['userprofile'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@userprofile_router.post('/', response_model=UserProfileOutSchema)
async def userprofile_create(userprofile: UserProfileCreateSchema, db: Session = Depends(get_db)):
    userprofile_db = UserProfile(**userprofile.dict())
    db.add(userprofile_db)
    db.commit()
    db.refresh(userprofile_db)
    return userprofile_db


@userprofile_router.get('/', response_model=List[UserProfileOutSchema])
async def userprofile_list(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@userprofile_router.put('/', response_model=UserProfileOutSchema)
async def userprofile_update(user_id, user_data: UserProfileCreateSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if user_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday adam jok')
    for user_key, user_value in user_data.dict().items():
        setattr(user_db, user_key, user_value)
    db.commit()
    db.refresh(user_db)
    return user_db


@userprofile_router.get('/{user_id: int}', response_model=UserProfileOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if user_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    return user_db


@userprofile_router.delete('/')
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if user_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(user_db)
    db.commit()
    return {'answer db': 'success deleted user'}
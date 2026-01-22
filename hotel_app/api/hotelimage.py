from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import HotelImage
from hotel_app.database.schema import HotelImageOutSchema, HotelImageCreateSchema
from sqlalchemy.orm import Session
from typing import List

hotelImage_router = APIRouter(prefix='/hotelImage', tags=['hotelImage'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@hotelImage_router.post('/', response_model=HotelImageOutSchema)
async def hotelImage_create(hotelImage: HotelImageCreateSchema, db: Session = Depends(get_db)):
    hotelImage_db = HotelImage(**hotelImage.dict())
    db.add(hotelImage_db)
    db.commit()
    db.refresh(hotelImage_db)
    return hotelImage_db


@hotelImage_router.get('/', response_model=List[HotelImageOutSchema])
async def hotelImage_list(db: Session = Depends(get_db)):
    return db.query(HotelImage).all()


@hotelImage_router.put('/', response_model=HotelImageOutSchema)
async def hotelImage_update(hotelImage_id, hotelImage_data: HotelImageCreateSchema, db: Session = Depends(get_db)):
    hotelImage_db = db.query(HotelImage).filter(HotelImage.id == hotelImage_id).first()
    if hotelImage_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    for hotelImage_key, hotelImage_value in hotelImage_data.dict().items():
        setattr(hotelImage_db, hotelImage_key, hotelImage_value)
    db.commit()
    db.refresh(hotelImage_db)
    return hotelImage_db


@hotelImage_router.get('/{hotelImage_id: int}', response_model=HotelImageOutSchema)
async def detail_hotelImage(hotelImage_id: int, db: Session = Depends(get_db)):
    hotelImage_db = db.query(HotelImage).filter(HotelImage.id == hotelImage_id).first()
    if hotelImage_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    return hotelImage_db


@hotelImage_router.delete('/')
async def delete_hotelImage(hotelImage_id: int, db: Session = Depends(get_db)):
    hotelImage_db = db.query(HotelImage).filter(HotelImage.id == hotelImage_id).first()
    if hotelImage_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(hotelImage_db)
    db.commit()
    return {'answer db': 'success deleted user'}
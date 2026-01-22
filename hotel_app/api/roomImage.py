from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import RoomImage
from hotel_app.database.schema import RoomImageOutSchema, RoomImageCreateSchema
from sqlalchemy.orm import Session
from typing import List

roomImage_router = APIRouter(prefix='/roomImage', tags=['roomImage'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@roomImage_router.post('/', response_model=RoomImageOutSchema)
async def room_create(roomImage: RoomImageCreateSchema, db: Session = Depends(get_db)):
    roomImage_db = RoomImage(**roomImage.dict())
    db.add(roomImage_db)
    db.commit()
    db.refresh(roomImage_db)
    db.refresh(roomImage_db)
    return roomImage_db


@roomImage_router.get('/', response_model=List[RoomImageOutSchema])
async def roomImage_list(db: Session = Depends(get_db)):
    return db.query(RoomImage).all()


@roomImage_router.put('/', response_model=RoomImageOutSchema)
async def roomImage_updata(roomImage_id, roomImage_data: RoomImageCreateSchema, db: Session = Depends(get_db)):
    roomImage_db = db.query(RoomImage).filter(RoomImage == roomImage_id).first()
    if roomImage_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday adam jok')
    for roomImage_key, roomImage_value in roomImage_data.dict().items():
        setattr(roomImage_db, roomImage_key, roomImage_value)
    db.commit()
    db.refresh(roomImage_db)
    return roomImage_db


@roomImage_router.get('/{roomIamge_id: int', response_model=RoomImageOutSchema)
async def detail_roomImage(roomImage_id: int, db: Session = Depends(get_db)):
    roomImage_db = db.query(RoomImage).filter(RoomImage.id == roomImage_id).first()
    if roomImage_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    return roomImage_db


@roomImage_router.delete('/')
async def delete_roomImage(roomImage_id: int, db: Session = Depends(get_db)):
    roomImage_db = db.query(RoomImage).filter(RoomImage.id == roomImage_id).first()
    if roomImage_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(roomImage_db)
    db.commit()
    return {'answer db': 'success deleted user'}
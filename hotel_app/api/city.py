from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import Country, City
from hotel_app.database.schema import CityOutSchema, CityCreateSchema
from sqlalchemy.orm import Session
from typing import List

city_router = APIRouter(prefix='/city', tags=['city'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@city_router.post('/', response_model=CityOutSchema)
async def city_create(city: CityCreateSchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get('/', response_model=List[CityOutSchema])
async def city_list(db: Session = Depends(get_db)):
    return db.query(City).all()


@city_router.put('/', response_model=CityOutSchema)
async def city_update(city_id, city_data: CityCreateSchema, db: Session = Depends(get_db)):
    city_db = db.query(Country).filter(City.id == city_id).first()
    if city_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    for city_key, city_value in city_data.dicta().items:
        setattr(city_db, city_key, city_value)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get('/{city_id: int', response_model=CityOutSchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if city_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(city_db)
    db.commit()
    return {'answer db': 'success deleted user'}


@city_router.delete('/')
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if city_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(city_db)
    db.commit()
    return {'answer db': 'success deleted user'}

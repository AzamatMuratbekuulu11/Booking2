from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.api.city import get_db
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import Service
from hotel_app.database.schema import ServiceOutSchema, ServiceCreateSchema
from sqlalchemy.orm import Session
from typing import List

service_router = APIRouter(prefix='/service', tags=['service'])


async def get_dba():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@service_router.post('/', response_model=ServiceOutSchema)
async def service_greate(service: ServiceCreateSchema, db: Session = Depends(get_db)):
    service_db = Service(**service.dict())
    db.add(service_db)
    db.commit()
    db.refresh(service_db)
    return service_db


@service_router.get('/', response_model=List[ServiceOutSchema])
async def service_list(db: Session = Depends(get_db)):
    return db.query(Service).all()


@service_router.put('/', response_model=ServiceOutSchema)
async def service_update(service_id, service_data: ServiceCreateSchema, db: Session = Depends(get_db)):
    service_db = db .query(Service).filter(Service.id == service_id).first()
    if service_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    for service_key, service_value in service_data.dict().items():
        setattr(service_db, service_key, service_value)
    db.commit()
    db.refresh(service_db)
    return service_db


@service_router.get('/{service_id: int', response_model=ServiceOutSchema)
async def detail_service(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()
    if service_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    return service_db


@service_router.delete('/')
async def delete_service(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()
    if service_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(service_db)
    db.commit()
    return {'answer db': 'success deleted user'}
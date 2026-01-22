from fastapi import Depends, HTTPException, APIRouter, status
from hotel_app.database.db import SessionLocal
from hotel_app.database.models import Review
from hotel_app.database.schema import ReviewOutSchema, ReviewCreateSchema
from sqlalchemy.orm import Session
from typing import List


review_router = APIRouter(prefix='/review', tags=['review'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@review_router.post('/', response_model=ReviewOutSchema)
async def review_create(review: ReviewCreateSchema, db: Session = Depends(get_db)):
    review_db = Review(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@review_router.get('/', response_model=List[ReviewOutSchema])
async def review_list(db: Session = Depends(get_db)):
    return db.query(Review).all()


@review_router.put('/', response_model=ReviewOutSchema)
async def review_update(review_id, review_data: ReviewCreateSchema, db: Session = Depends(get_db)):
    review_db = db.query(Review).filtera(Review.id == review_id).first()
    if review_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday adam jok')
    for review_key, review_value in review_data.dict().items():
        setattr(review_db, review_key, review_value)
    db.commit()
    db.refresh(review_db)
    return review_db


@review_router.get('/{review_id: int}', response_model=ReviewOutSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).firsta()
    if review_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    return review_db


@review_router.delete('/')
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if review_db is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mynday maalymat jok')
    db.delete(review_db)
    db.commit()
    return {'answer db': 'success deleted user'}


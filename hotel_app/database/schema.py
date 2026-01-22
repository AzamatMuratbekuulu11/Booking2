from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import RoleChoices
from datetime import datetime, date
from .models import Room_statusChoices


class CountryCreateSchema(BaseModel):
    country_image: Optional[str]
    country_name: str


class CountryOutSchema(BaseModel):
    id: int
    country_image: Optional[str]
    country_name: str


class UserProfileCreateSchema(BaseModel):
    country_id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: int
    phone_number: Optional[str]
    role: RoleChoices
    created_date: datetime


class UserProfileOutSchema(BaseModel):
    id: int
    country_id: int
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: int
    phone_number: Optional[str]
    role: RoleChoices
    created_date: datetime


class UserProfileLoginSchema(BaseModel):
    username: str
    password: str

    class Config:
        from_attributes = True


class CityCreateSchema(BaseModel):
    city_image: Optional[str]
    city_name: str


class CityOutSchema(BaseModel):
    id: int
    city_image: Optional[str]
    city_name: str


class ServiceCreateSchema(BaseModel):
    service_image: Optional[str]
    service_name: str


class ServiceOutSchema(BaseModel):
    id: int
    service_image: Optional[str]
    service_name: str


class HotelCreateSchema(BaseModel):
    hotel_name: str
    city_id: int
    country_id: int
    hotel_stars: int
    street: str
    postal_index: int
    description: str
    owner_id: int


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    city_id: int
    country_id: int
    hotel_stars: int
    street: str
    postal_index: int
    description: str
    owner_id: int


class HotelImageCreateSchema(BaseModel):
    hotel_image_id: int


class HotelImageOutSchema(BaseModel):
    id: int
    hotel_image_id: int


class RoomCreateSchema(BaseModel):
    hotel_id: int
    room_number: int
    status: Room_statusChoices
    price: int
    room_description: str


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    status: Room_statusChoices
    price: int
    room_description: str


class RoomImageCreateSchema(BaseModel):
    room_image: str
    room_id: int


class RoomImageOutSchema(BaseModel):
    id: int
    room_image: str
    room_id: int


class BookingCreateSchema(BaseModel):
    hotel_id: int
    room_id: int
    user_id: int


class BookingOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_id: int
    user_id: int


class ReviewCreateSchema(BaseModel):
    created_data: datetime
    hotel_id: int
    user_id: int
    comment: str


class ReviewOutSchema(BaseModel):
    id: int
    created_data: datetime
    hotel_id: int
    user_id: int
    comment: str
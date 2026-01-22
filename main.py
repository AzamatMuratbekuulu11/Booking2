from fastapi import FastAPI
import uvicorn
from hotel_app.api import (country, userprofile, city,
                           service, hotel, hotelimage,
                           room, roomImage, booking, review, auth)

hotel_app = FastAPI(title='FastApi_Booking')
hotel_app.include_router(country.country_router)
hotel_app.include_router(userprofile.userprofile_router)
hotel_app.include_router(city.city_router)
hotel_app.include_router(service.service_router)
hotel_app.include_router(hotel.hotel_router)
hotel_app.include_router(hotelimage.hotelImage_router)
hotel_app.include_router(room.room_router)
hotel_app.include_router(roomImage.roomImage_router)
hotel_app.include_router(booking.booking_router)
hotel_app.include_router(review.review_router)
hotel_app.include_router(auth.auth_router)

if __name__ == '__main__':
    uvicorn.run(hotel_app, host='127.0.0.1', port=8001)




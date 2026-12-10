from fastapi import APIRouter , Query
from backend.db import SessionLocal
from backend.models import Hotel
from backend.schemas import HotelResponse

r = APIRouter()

@r.get("/", response_model= list[HotelResponse])
def search_hotels(
    city: str,
    max_price : float = Query(default=None, description="Maximum price for the hotels"),
    min_rating : float = Query(default = None, description="Minimum rating for the hotels") 
):
    db = SessionLocal()
    try:
        hotels = db.query(Hotel).filter(Hotel.city == city)
        if max_price is not None:
            hotels = hotels.filter(Hotel.price_per_night <= max_price)
        if min_rating is not None:
            hotels = hotels.filter(Hotel.rating >= min_rating)
        hotels = hotels.order_by(Hotel.price_per_night.asc()).all()
        
    finally:
        db.close()
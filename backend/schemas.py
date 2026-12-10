from pydantic import BaseModel , ConfigDict

class FlightResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    airline: str
    source: str
    destination: str
    departure_time: str
    price: float

class HotelResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    city: str
    price_per_night: float
    rating: float

class ActivityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    city: str
    category: str
    price: float
    rating: float
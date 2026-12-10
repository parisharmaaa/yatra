from fastapi import APIRouter
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from backend.db import SessionLocal
from backend.models import Flight
from fastapi import Query
from backend.schemas import FlightResponse

engine = create_engine("sqlite:///./yatra.db", connect_args={"check_same_thread": False})
session = sessionmaker(bind=engine)

r = APIRouter()

@r.get("/", response_model= list[FlightResponse])
def search_flights(source: str, destination: str , max_price: float = Query(default=None, description="Maximum price for the flights")):
    db = SessionLocal()
    
    try:
        flights = db.query(Flight).filter(
            Flight.source == source,
            Flight.destination == destination
        )
        if max_price is not None:
            flights = flights.filter(Flight.price <= max_price)
        flights = flights.order_by(Flight.price.asc()).all()
        return flights
    finally:
        db.close()
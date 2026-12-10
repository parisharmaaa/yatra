from backend.db import Base
from sqlalchemy import Column, Integer, String, Float

class Flight(Base):
    __tablename__ = "flights"

    id = Column(Integer, primary_key=True, index=True)
    airline = Column(String, index=True)
    source = Column(String, index=True)
    destination = Column(String, index=True)
    price = Column(Float, index=True)


class Hotel(Base):
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    city = Column(String, index=True)
    price_per_night = Column(Float, index=True)
    rating = Column(Float, index=True)


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key= True, index=True)
    name = Column(String , index=True)
    city = Column(String, index = True)
    category = Column(String, index=True)
    price = Column(Float, index=True)
    rating = Column(Float, index=True) 
    


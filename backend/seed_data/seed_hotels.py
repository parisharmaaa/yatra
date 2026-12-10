from backend.db import SessionLocal
from backend.models import Hotel

db = SessionLocal()

try:
    hotels = [
        Hotel(name="The Grand Palace", city="Indore", price_per_night=3500, rating=4.5),
        Hotel(name="Hotel Paradise", city="Indore", price_per_night=2200, rating=4.0),
        Hotel(name="Radisson Blu", city="Indore", price_per_night=5000, rating=4.7),

        Hotel(name="Taj Palace", city="Delhi", price_per_night=8500, rating=4.8),
        Hotel(name="Hotel City Inn", city="Delhi", price_per_night=2800, rating=3.9),
        Hotel(name="The Royal Stay", city="Delhi", price_per_night=4200, rating=4.3),

        Hotel(name="Sea View Resort", city="Goa", price_per_night=6500, rating=4.6),
        Hotel(name="Beach Paradise", city="Goa", price_per_night=4000, rating=4.2),
        Hotel(name="Palm Resort", city="Goa", price_per_night=5500, rating=4.5),

        Hotel(name="Marine Hotel", city="Mumbai", price_per_night=6000, rating=4.4),
        Hotel(name="City Comfort", city="Mumbai", price_per_night=3200, rating=4.0),
        Hotel(name="Grand Hyatt", city="Mumbai", price_per_night=9000, rating=4.8),
    ]

    existing_hotels = { 
        (h.name,h.city, h.price_per_night, h.rating)
        for h in db.query(Hotel).all()
    }

    new_hotels = [
        h for h in hotels
        if (h.name , h.city , h.price_per_night , h.rating) not in existing_hotels
    ]

    db.add_all(new_hotels)
    db.commit()

    print(f"total hotels: {db.query(Hotel).count()}")

except Exception as e:
    db.rollback()
    print(f"Error occurred: {e}")

finally:
    db.close()
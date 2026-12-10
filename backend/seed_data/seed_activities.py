from backend.db import SessionLocal
from backend.models import Activity

db = SessionLocal()

try:
    activites = [

        Activity(name="Rajwada Palace Tour", city="Indore", category="Sightseeing", price=300, rating=4.5),
        Activity(name="Sarafa Food Walk", city="Indore", category="Food Tour", price=500, rating=4.8),
        Activity(name="Adventure Park", city="Indore", category="Adventure", price=800, rating=4.2),

        Activity(name="Red Fort Tour", city="Delhi", category="Sightseeing", price=600, rating=4.7),
        Activity(name="Delhi Food Walk", city="Delhi", category="Food Tour", price=700, rating=4.6),
        Activity(name="Delhi Heritage Walk", city="Delhi", category="Cultural", price=400, rating=4.4),

        Activity(name="Goa Scuba Diving", city="Goa", category="Adventure", price=2500, rating=4.9),
        Activity(name="Goa Boat Cruise", city="Goa", category="Water Sports", price=1200, rating=4.6),
        Activity(name="Beach Parasailing", city="Goa", category="Adventure", price=1800, rating=4.5),

        Activity(name="Gateway of India Tour", city="Mumbai", category="Sightseeing", price=400, rating=4.5),
        Activity(name="Mumbai Food Tour", city="Mumbai", category="Food Tour", price=900, rating=4.7),
        Activity(name="Elephanta Caves Tour", city="Mumbai", category="Cultural", price=1000, rating=4.6),

        Activity(name="Bangalore City Tour", city="Bangalore", category="Sightseeing", price=500, rating=4.3),
        Activity(name="Nandi Hills Trip", city="Bangalore", category="Nature", price=1500, rating=4.8),
        Activity(name="Bangalore Go-Karting", city="Bangalore", category="Adventure", price=1000, rating=4.4),
    ]

    print(len(activites))

    db.add_all(activites)
    db.commit()
    print(f"Total activities: {db.query(Activity).count()}")
except Exception as e:
    db.rollback()
    print(f"Error occurred: {e}")

finally:
    db.close()

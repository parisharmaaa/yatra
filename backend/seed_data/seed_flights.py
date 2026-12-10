from backend.db import SessionLocal
from backend.models import Flight

db = SessionLocal()
try:
    flights = [
        Flight(airline="Air India", source="Indore", destination="Delhi", price=4500.0),
        Flight(airline="IndiGo", source="Indore", destination="Delhi", price=3800.0),
        Flight(airline="Air India", source="Mumbai", destination="Goa", price=5200.0),
        Flight(airline="IndiGo", source="Delhi", destination="Mumbai", price=4100.0),
        Flight(airline="Vistara", source="Indore", destination="Mumbai", price=4200),
        Flight(airline="IndiGo", source="Indore", destination="Bangalore", price=5500),
        Flight(airline="Air India", source="Indore", destination="Hyderabad", price=4800),
        Flight(airline="IndiGo", source="Delhi", destination="Bangalore", price=6200),
        Flight(airline="Air India", source="Delhi", destination="Goa", price=5800),
        Flight(airline="Vistara", source="Mumbai", destination="Delhi", price=4900),
        Flight(airline="IndiGo", source="Mumbai", destination="Bangalore", price=4500),
        Flight(airline="Air India", source="Bangalore", destination="Delhi", price=6100),
        Flight(airline="IndiGo", source="Hyderabad", destination="Mumbai", price=3900),
        Flight(airline="Vistara", source="Goa", destination="Delhi", price=6500),
        Flight(airline="Air India", source="Bangalore", destination="Goa", price=5700),
    ]
    db.add_all(flights)
    db.commit()
    print("successful")

except Exception as e:
    db.rollback()
    print(f"Error occurred: {e}")
finally:
    db.close()

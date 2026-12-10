from fastapi import APIRouter , Query
from backend.db import SessionLocal
from backend.models import Activity

r = APIRouter()

@r.get("/")
def search_activities(
    city: str,
    category: str | None = Query(default=None),
    max_price: float | None = Query(default=None, description="Maximum price for the activities"),
    min_rating: float | None = Query(default=None, description="Minimum rating for the activities")
):
    db = SessionLocal()
    try:
        activities = db.query(Activity).filter(Activity.city == city)
        if category is not None:
            activities = activities.filter(Activity.category == category)
        if max_price is not None:
            activities = activities.filter(Activity.price <= max_price)
        if min_rating is not None:
            activities = activities.filter(Activity.rating >= min_rating)
        activities = activities.order_by(Activity.price.asc()).all()
        return activities
    finally:
        db.close()
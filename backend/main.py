from fastapi import FastAPI
from backend.db import engine, Base
from backend.models import Flight , Hotel , Activity
from backend.routers.hotels import r as hotel_router
from backend.routers.flights import r
from backend.routers.activities import r as activity_router
Base.metadata.create_all(bind=engine)

app = FastAPI(title="yatra", version="1.0.0")
app.include_router(r, prefix="/api/flights")
app.include_router(hotel_router, prefix="/api/hotels", tags=["Hotels"])
app.include_router(activity_router, prefix="/api/activities", tags=["Activities"])

@app.get("/")
def read_root():
    return {"Hello": "World"}
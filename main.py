from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import SessionLocal, engine # pyright: ignore[reportMissingImports]
from models.trip import Trip
from database import Base # pyright: ignore[reportMissingImports]

Base.metadata.create_all(bind=engine)

app = FastAPI()

class TripCreate(BaseModel):
    destination: str
    price: float
    date: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/trips")
def create_trip(trip: TripCreate, db: Session = Depends(get_db)):
    new_trip = Trip(
        destination=trip.destination,
        price=trip.price,
        date=trip.date
    )
    db.add(new_trip)
    db.commit()
    db.refresh(new_trip)
    return new_trip

@app.get("/trips")
def get_trips(db: Session = Depends(get_db)):
    return db.query(Trip).all()

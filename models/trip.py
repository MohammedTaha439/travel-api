from sqlalchemy import Column, Integer, String, Float
from database import Base # pyright: ignore[reportMissingImports]

class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    destination = Column(String, index=True)
    price = Column(Float)
    date = Column(String)

from sqlalchemy import Column, Integer, String, Float
from .database import Base

class AddressModel(Base):
    """
    SQLAlchemy ORM model representing the 'addresses' table.
    """
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    street_address = Column(String, nullable=False)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    country = Column(String, nullable=False)
    
    # Coordinates (using Float)
    latitude = Column(Float, nullable=False, index=True)
    longitude = Column(Float, nullable=False, index=True)

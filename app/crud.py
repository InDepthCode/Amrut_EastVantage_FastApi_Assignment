from sqlalchemy.orm import Session
from . import models, schemas, utils

def get_address(db: Session, address_id: int):
    """Fetch a single address by its ID."""
    return db.query(models.AddressModel).filter(models.AddressModel.id == address_id).first()

def get_addresses(db: Session, skip: int = 0, limit: int = 100):
    """Fetch multiple addresses with optional pagination."""
    return db.query(models.AddressModel).offset(skip).limit(limit).all()

def create_address(db: Session, address: schemas.AddressCreate):
    """Create a new address in the database."""
    db_address = models.AddressModel(**address.model_dump())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address

def update_address(db: Session, address_id: int, address_data: schemas.AddressUpdate):
    """Update an existing address."""
    db_address = get_address(db, address_id=address_id)
    if not db_address:
        return None

    update_data = address_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_address, key, value)

    db.commit()
    db.refresh(db_address)
    return db_address

def delete_address(db: Session, address_id: int):
    """Delete an address by ID."""
    db_address = get_address(db, address_id=address_id)
    if db_address:
        db.delete(db_address)
        db.commit()
        return True
    return False

def get_addresses_within_distance(db: Session, lat: float, lon: float, distance_km: float):
    """
    Find all addresses within a given distance of specific coordinates.
    Optimized to use a bounding box filter on SQLite first, 
    then precise Haversine distance in Python.
    """
    # 1. Fetch initial bounding box
    min_lat, max_lat, min_lon, max_lon = utils.get_bounding_box(lat, lon, distance_km)

    # 2. Query SQLite applying the bounding box
    # This prevents loading the entire dataset into memory for large databases
    query = db.query(models.AddressModel).filter(
        models.AddressModel.latitude >= min_lat,
        models.AddressModel.latitude <= max_lat,
        models.AddressModel.longitude >= min_lon,
        models.AddressModel.longitude <= max_lon
    )
    
    potential_addresses = query.all()

    # 3. Apply precise Haversine filter
    nearby_addresses = []
    for address in potential_addresses:
        dist = utils.calculate_distance(lat, lon, address.latitude, address.longitude)
        if dist <= distance_km:
            nearby_addresses.append(address)

    return nearby_addresses

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

from .. import crud, schemas
from ..database import get_db

router = APIRouter(
    prefix="/addresses",
    tags=["addresses"]
)

@router.post("/", response_model=schemas.AddressResponse, status_code=201)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    """
    Create a new address.
    """
    return crud.create_address(db=db, address=address)

@router.get("/nearby", response_model=List[schemas.AddressResponse])
def get_nearby_addresses(
    latitude: float = Query(..., ge=-90.0, le=90.0, description="Center latitude"),
    longitude: float = Query(..., ge=-180.0, le=180.0, description="Center longitude"),
    distance_km: float = Query(10.0, gt=0, description="Radius in kilometers"),
    db: Session = Depends(get_db)
):
    """
    Retrieve all addresses within a given distance of specific coordinates.
    """
    addresses = crud.get_addresses_within_distance(db, lat=latitude, lon=longitude, distance_km=distance_km)
    return addresses

@router.get("/{address_id}", response_model=schemas.AddressResponse)
def read_address(address_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific address by its ID.
    """
    db_address = crud.get_address(db, address_id=address_id)
    if db_address is None:
        raise HTTPException(status_code=404, detail="Address not found")
    return db_address

@router.get("/", response_model=List[schemas.AddressResponse])
def list_addresses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    List multiple addresses, supports pagination.
    """
    return crud.get_addresses(db, skip=skip, limit=limit)

@router.put("/{address_id}", response_model=schemas.AddressResponse)
def update_address(address_id: int, address_data: schemas.AddressUpdate, db: Session = Depends(get_db)):
    """
    Update an existing address.
    """
    db_address = crud.update_address(db, address_id=address_id, address_data=address_data)
    if db_address is None:
        raise HTTPException(status_code=404, detail="Address not found")
    return db_address

@router.delete("/{address_id}", status_code=204)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    """
    Delete a specific address.
    """
    success = crud.delete_address(db, address_id=address_id)
    if not success:
        raise HTTPException(status_code=404, detail="Address not found")
    return

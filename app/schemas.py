from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class AddressBase(BaseModel):
    name: str = Field(..., description="Name of the person or location")
    street_address: str = Field(..., description="Street address (e.g., 123 Main St)")
    city: str = Field(..., description="City")
    state: str = Field(..., description="State or Province")
    country: str = Field(..., description="Country")
    latitude: float = Field(..., ge=-90.0, le=90.0, description="Latitude must be between -90 and 90")
    longitude: float = Field(..., ge=-180.0, le=180.0, description="Longitude must be between -180 and 180")

class AddressCreate(AddressBase):
    pass

class AddressUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Name of the person or location")
    street_address: Optional[str] = Field(None, description="Street address")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State or Province")
    country: Optional[str] = Field(None, description="Country")
    latitude: Optional[float] = Field(None, ge=-90.0, le=90.0, description="Latitude must be between -90 and 90")
    longitude: Optional[float] = Field(None, ge=-180.0, le=180.0, description="Longitude must be between -180 and 180")

class AddressResponse(AddressBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

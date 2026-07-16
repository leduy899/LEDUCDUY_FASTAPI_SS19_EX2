from typing import List, Optional
from pydantic import BaseModel, ConfigDict

class PackageBase(BaseModel):
    package_code: str
    weight: float
    warehouse_id: int

class PackageResponse(PackageBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class PackageUpdate(BaseModel):
    package_code: Optional[str] = None
    weight: Optional[float] = None
    warehouse_id: Optional[int] = None


class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str

class WarehouseResponse(WarehouseCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

class WarehouseDetailResponse(WarehouseResponse):
    packages: List[PackageResponse] = []

    model_config = ConfigDict(from_attributes=True)


class WaybillResponse(BaseModel):
    id: int
    tracking_number: str
    shipping_status: str
    package_id: int

    model_config = ConfigDict(from_attributes=True)
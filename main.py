from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models 
import schemas
import services

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post(
    "/warehouses", 
    response_model=schemas.WarehouseResponse, 
    status_code=status.HTTP_201_CREATED,
    tags=["Warehouses"]
)
def create_warehouse(warehouse_in: schemas.WarehouseCreate, db: Session = Depends(get_db)):
    return services.create_warehouse(db=db, warehouse_data=warehouse_in)

@app.get(
    "/warehouses/{warehouse_id}", 
    response_model=schemas.WarehouseDetailResponse, 
    status_code=status.HTTP_200_OK,
    tags=["Warehouses"]
)
def get_warehouse_detail(warehouse_id: int, db: Session = Depends(get_db)):
    return services.get_warehouse_by_id(db=db, warehouse_id=warehouse_id)


@app.patch(
    "/packages/{package_id}", 
    response_model=schemas.PackageResponse, 
    status_code=status.HTTP_200_OK,
    tags=["Packages"]
)
def update_package_detail(
    package_id: int, 
    package_in: schemas.PackageUpdate, 
    db: Session = Depends(get_db)
):
    return services.update_package(db=db, package_id=package_id, update_data=package_in)


@app.delete(
    "/waybills/{waybill_id}", 
    status_code=status.HTTP_200_OK,
    tags=["Waybills"]
)
def delete_waybill_by_id(waybill_id: int, db: Session = Depends(get_db)):
    services.delete_waybill(db=db, waybill_id=waybill_id)
    return {"message": f"Đã xóa thành công vận đơn có ID {waybill_id} khỏi hệ thống."}
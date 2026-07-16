from sqlalchemy.orm import Session
from models import Warehouse, Package, Waybill
from schemas import WarehouseCreate, PackageUpdate
from fastapi import HTTPException, status

def create_warehouse(db: Session, warehouse_data: WarehouseCreate):
    db_warehouse = Warehouse(**warehouse_data.model_dump())
    try:
        db.add(db_warehouse)
        db.commit()
        db.refresh(db_warehouse)
        return db_warehouse
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi thêm nhà kho: {str(e)}"
        )

def get_warehouse_by_id(db: Session, warehouse_id: int):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy nhà kho với ID {warehouse_id}"
        )
    return warehouse

def update_package(db: Session, package_id: int, update_data: PackageUpdate):
    db_package = db.query(Package).filter(Package.id == package_id).first()
    if not db_package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy kiện hàng với ID {package_id}"
        )
    data_to_update = update_data.model_dump(exclude_unset=True)
    
    if "warehouse_id" in data_to_update:
        warehouse_exists = db.query(Warehouse).filter(Warehouse.id == data_to_update["warehouse_id"]).first()
        if not warehouse_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Nhà kho với ID {data_to_update['warehouse_id']} không tồn tại."
            )

    try:
        for key, value in data_to_update.items():
            setattr(db_package, key, value)
        db.commit()
        db.refresh(db_package)
        return db_package
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi cập nhật kiện hàng: {str(e)}"
        )

def delete_waybill(db: Session, waybill_id: int):
    db_waybill = db.query(Waybill).filter(Waybill.id == waybill_id).first()
    if not db_waybill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy vận đơn với ID {waybill_id}"
        )
    
    try:
        db.delete(db_waybill)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi xóa vận đơn: {str(e)}"
        )
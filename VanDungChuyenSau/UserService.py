from models import InventoryModel
from schemas import InventoryCreate
from sqlalchemy.orm import Session

def create_inventory(ship:InventoryCreate,db:Session):
    check = db.query(InventoryModel).filter(InventoryModel.warehouse_code==ship.warehouse_code).first()
    if check:
        return None
    new_inventory=InventoryModel(warehouse_code=ship.warehouse_code)
    db.add(new_inventory)
    db.commit
    db.refresh(new_inventory)
    
    return new_inventory

def get_all_inventory(db:Session):
    return db.query(InventoryModel).all()
    
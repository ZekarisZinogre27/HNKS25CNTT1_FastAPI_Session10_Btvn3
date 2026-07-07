from fastapi import FastAPI, HTTPException, status, Depends

from database import *
from models import *
from schemas import *
from UserService import *

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db=LocalSession()
    try:
        yield db
    finally:
        db.close()
        
@app.post('inventory', response_class=InventoryRespone,status_code=status.HTTP_201_CREATED)
def add_shipment(ship:InventoryCreate,db:Session=Depends(get_db)):
    check= create_inventory(ship,db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vận đơn này đã được khởi tạo trước đó"
        )
    return check

@app.get('/shipments', response_class=InventoryRespone,status_code=status.HTTP_200_OK)
def get_all(db:Session=Depends(get_db)):
    return get_all_inventory()
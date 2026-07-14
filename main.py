from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import MenuItem
from schemas import MenuItemCreate, MenuItemUpdate

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get('/')
def check_server():
    return {
        "message": "API đang chạy",
        "data": None
    }

@app.get('/menu-items')
def all_menu(db: Session = Depends(get_db)):
    items = db.query(MenuItem).all()
    return {
        "message": "Danh sách món ăn",
        "data": items
    }

@app.get('/menu-items/{item_id}')
def get_id(
    item_id: int,
    db: Session = Depends(get_db)
):
    item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()
    if not item:
        return {
            "message": "Không tìm thấy món ăn",
            "data": None
        }
    return {
        "message": "Lấy chi tiết món ăn thành công",
        "data": item
    }

@app.post('/menu-items')
def add_menu(
    menu: MenuItemCreate,
    db: Session = Depends(get_db)
):
    new_item = MenuItem(
        item_name=menu.item_name,
        category=menu.category,
        price=menu.price,
        status=menu.status
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return {
        "message": "Thêm món ăn thành công",
        "data": new_item
    }

# @app.put('/menu-items/{item_id}')
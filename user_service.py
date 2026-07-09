from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import MenuItem
from schemas import MenuItemCreate, MenuItemUpdate

def get_all_items(db: Session):
    return db.query(MenuItem).all()

def get_item_by_id(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return item

def create_menu_item(db: Session, item_data: MenuItemCreate):
    try:
        existing = db.query(MenuItem).filter(MenuItem.dish_code == item_data.dish_code).first()
        if existing:
            raise HTTPException(status_code=400, detail="Dish code already exists")
        
        new_item = MenuItem(**item_data.model_dump())
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return new_item
    except Exception as e:
        db.rollback()
        raise e

def update_menu_item(db: Session, item_id: int, item_data: MenuItemUpdate):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    
    try:
        update_data = item_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(item, key, value)
        
        db.commit()
        db.refresh(item)
        return item
    except Exception as e:
        db.rollback()
        raise e

def delete_menu_item(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    
    try:
        db.delete(item)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e
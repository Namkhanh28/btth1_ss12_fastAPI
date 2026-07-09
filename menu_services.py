from sqlalchemy.orm import Session
from session13.PYTHON_FASTAPI_BTTH1_SS13.schema import CreateMenu, UpdateMenu
from session13.PYTHON_FASTAPI_BTTH1_SS13.models import MenuItem



def create_menu_service(new_menu: CreateMenu, db: Session):
    menu = MenuItem(**new_menu.model_dump())
    existed = db.query(MenuItem).filter(MenuItem.dish_code == new_menu.dish_code).first()
    if existed:
        return None
    db.add(menu)
    db.commit()
    db.refresh(menu)
    return menu

def get_all_menu_service(db: Session):
    all_menu = db.query(MenuItem).all()
    return all_menu

def get_menu_by_id_service(id: int, db: Session):
    menu = db.query(MenuItem).filter(MenuItem.id == id).first()
    if not menu:
        return None
    return menu

def update_menu_service(id: int, upd_menu: UpdateMenu, db: Session):
    menu = db.query(MenuItem).filter(MenuItem.id == id).first()
    if not menu:
        return None
    existed_code = db.query(MenuItem).filter(MenuItem.dish_code == upd_menu.dish_code, MenuItem.id != id).first()
    if existed_code:
        return 'Existed'
    
    for key, value in upd_menu.model_dump(exclude_unset=True).items():
        setattr(menu, key, value)
        
    db.commit()
    db.refresh(menu)
    return menu

def delete_menu_service(id: int, db: Session):
    menu = db.query(MenuItem).filter(MenuItem.id == id).first()
    if not menu:
        return None
    db.delete(menu)
    db.commit()
    return menu
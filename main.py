from fastapi import FastAPI, Request, HTTPException, status, Depends
from session13.PYTHON_FASTAPI_BTTH1_SS13.schema import CreateMenu, UpdateMenu
from session13.PYTHON_FASTAPI_BTTH1_SS13.response import create_response
from session13.PYTHON_FASTAPI_BTTH1_SS13.menu_services import create_menu_service, get_all_menu_service, get_menu_by_id_service, update_menu_service, delete_menu_service
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from session13.PYTHON_FASTAPI_BTTH1_SS13.database import get_db


app = FastAPI()

class CustomHTTPException(HTTPException):
    def __init__(self, status_code, message, detail = None, headers = None):
        super().__init__(status_code, detail, headers)
        self.message = message

@app.exception_handler(CustomHTTPException)
def http_exception_handler(
    request: Request,
    exc: CustomHTTPException
):
    response = create_response(request, exc.status_code, exc.message, error=exc.detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump()
    )

@app.post('/menu-items', status_code=status.HTTP_201_CREATED)
def create_menu(request: Request, new_menu: CreateMenu, db: Session = Depends(get_db)):
    new_menu = create_menu_service(new_menu,  db)
    if not new_menu:
        raise CustomHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message = 'Dish code existed',
            detail='Dish code existed'
        )
    return create_response(request, status.HTTP_201_CREATED, 'Thêm món ăn thành công', new_menu)

@app.get('/menu-items')
def get_all_menu(request: Request , db: Session =Depends(get_db)):
    menu = get_all_menu_service(db)
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        data= menu
    )

@app.get('/menu-items/{item_id}')
def get_menu_by_id(request: Request, item_id: int, db: Session =Depends(get_db)):
    menu = get_menu_by_id_service(item_id, db)
    if not menu:
        raise CustomHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Menu item not found',
            detail='Not Found'
        )
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        data= menu
    )
    

@app.put('/menu-items/{item_id}')
def update_menu(request: Request, item_id: int, upd_menu: UpdateMenu, db: Session = Depends(get_db)):
    menu = update_menu_service(item_id, upd_menu, db)
    if not menu:
        raise CustomHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Menu item not found',
            detail='Not Found'
        )
    if menu == 'Existed':
        raise CustomHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Dish code existed',
            detail='Existed'
        )
        
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        data= menu
    )
    
@app.delete('/menu-items/{item_id}')
def delete_menu(request: Request, item_id: int, db: Session = Depends(get_db)):
    menu_del = delete_menu_service(item_id, db)
    if not menu_del:
        raise CustomHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Menu item not found',
            detail='Not Found'
        )
        
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        data= menu_del
    )
    
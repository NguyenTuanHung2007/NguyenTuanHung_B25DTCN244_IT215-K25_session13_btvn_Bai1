from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import datetime
from database import engine, Base, get_db
import schemas, user_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

def format_response(status_code, message, data=None, error=None, path=""):
    return JSONResponse(
        status_code=status_code,
        content={
            "statusCode": status_code,
            "message": message,
            "error": error,
            "data": data,
            "path": path,
            "timestamp": datetime.now().isoformat()
        }
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    error_map = {404: "Not Found", 400: "Bad Request", 500: "Internal Server Error"}
    return format_response(
        status_code=exc.status_code,
        message=exc.detail,
        error=error_map.get(exc.status_code, "Error"),
        path=request.url.path
    )

@app.post("/menu-items")
def create_item(request: Request, item: schemas.MenuItemCreate, db: Session = Depends(get_db)):
    result = user_service.create_menu_item(db, item)
    data = schemas.MenuItemResponse.from_orm(result).model_dump()
    return format_response(201, "Thêm món ăn mới thành công", data, None, request.url.path)

@app.get("/menu-items")
def read_items(request: Request, db: Session = Depends(get_db)):
    items = user_service.get_all_items(db)
    data = [schemas.MenuItemResponse.from_orm(i).model_dump() for i in items]
    return format_response(200, "Lấy danh sách món ăn thành công", data, None, request.url.path)

@app.get("/menu-items/{item_id}")
def read_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    item = user_service.get_item_by_id(db, item_id)
    data = schemas.MenuItemResponse.from_orm(item).model_dump()
    return format_response(200, "Lấy thông tin món ăn thành công", data, None, request.url.path)

@app.put("/menu-items/{item_id}")
def update_item(item_id: int, request: Request, item_data: schemas.MenuItemUpdate, db: Session = Depends(get_db)):
    result = user_service.update_menu_item(db, item_id, item_data)
    data = schemas.MenuItemResponse.from_orm(result).model_dump()
    return format_response(200, "Cập nhật món ăn thành công", data, None, request.url.path)

@app.delete("/menu-items/{item_id}")
def delete_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    user_service.delete_menu_item(db, item_id)
    return format_response(200, "Xóa món ăn thành công", None, None, request.url.path)
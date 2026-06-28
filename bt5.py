"""
Chủ đề: Quản lý sách

Thiết kế endpoint

GET /books             : Lấy danh sách sách
GET /books/detail      : Xem chi tiết sách
POST /books            : Thêm sách
PUT /books/update      : Cập nhật sách
DELETE /books/delete   : Xóa sách
GET /books/statistics  : Thống kê sách

Endpoint mở rộng:
GET /books/newest      : Xem sách mới
GET /books/popular     : Xem sách phổ biến
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/books")
def get_books():
    return {"message": "Danh sách sách"}

@app.get("/books/detail")
def get_book_detail():
    return {"message": "Chi tiết sách"}

@app.post("/books")
def create_book():
    return {"message": "Thêm sách thành công"}

@app.put("/books/update")
def update_book():
    return {"message": "Cập nhật sách thành công"}

@app.delete("/books/delete")
def delete_book():
    return {"message": "Xóa sách thành công"}

@app.get("/books/statistics")
def book_statistics():
    return {"message": "Thống kê sách"}

@app.get("/books/newest")
def newest_books():
    return {"message": "Danh sách sách mới"}

@app.get("/books/popular")
def popular_books():
    return {"message": "Danh sách sách phổ biến"}

# Phần 1: Phân tích lỗi
# Câu 1: Khi gọi GET /products/1, vì sao API trả về 404 Not Found?

# Vì trong chương trình, endpoint được khai báo là:

# @app.get("/products/product_id")

# FastAPI hiểu đây là đường dẫn cố định (static path), không phải Path Parameter.

# Do đó:

# URL hợp lệ theo chương trình là:

# GET /products/product_id

# Khi gọi:

# GET /products/1

# FastAPI không tìm thấy endpoint nào khớp nên trả về:

# 404 Not Found
# Câu 2: Dòng code nào đang khai báo sai Path Parameter?

# Dòng sai là:

# @app.get("/products/product_id")
# Câu 3: Vì sao /products/product_id không phải là Path Parameter?

# Trong FastAPI, Path Parameter phải được đặt trong dấu ngoặc nhọn {}.

# Ví dụ đúng:

# "/products/{product_id}"

# Trong code hiện tại:

# "/products/product_id"

# product_id chỉ là một chuỗi ký tự bình thường nên FastAPI hiểu đây là đường dẫn cố định, không phải biến nhận dữ liệu từ URL.

# Câu 4: Endpoint đúng cần sửa thành gì?

# Cần sửa thành:

# @app.get("/products/{product_id}")

# Khi đó FastAPI sẽ lấy giá trị trên URL và truyền vào tham số:

# def get_product_detail(product_id: int):

# Ví dụ:

# GET /products/1

# ↓

# product_id = 1

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]


@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
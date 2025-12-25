from schemas import ProductBase
from fastapi import APIRouter, BackgroundTasks
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.requests import Request
from custom_log import log

router = APIRouter(
    prefix='/templates',
    tags=['templates']
)

# Khai báo thư mục chứa các file HTML
templates = Jinja2Templates(directory="templates")

# Hàm hỗ trợ ghi log cho template
def log_template_call(message: str):
    log("MyAPI", message)

@router.post("/products/{id}", response_class=HTMLResponse)
def get_product(
    id: str, 
    product: ProductBase, 
    request: Request,
    bt: BackgroundTasks
):
    # Thêm một tác vụ chạy ngầm để ghi log mà không làm chậm việc trả về giao diện
    bt.add_task(log_template_call, f"Template read for product with id {id}")
    
    # Trả về giao diện HTML kèm dữ liệu
    return templates.TemplateResponse(
        "product.html",
        {
            "request": request,
            "id": id,
            "title": product.title,
            "description": product.description,
            "price": product.price
        }
    )
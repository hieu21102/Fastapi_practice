from typing import Optional, List
from fastapi import APIRouter, Header, Cookie, Form
from fastapi.responses import Response, HTMLResponse, PlainTextResponse
from custom_log import log
import asyncio # 1. Dùng thư viện này để sleep không chặn (non-blocking)

router = APIRouter(
    prefix='/product',
    tags=['product']
)

products = ['watch', 'camera', 'phone']

# 2. Hàm mô phỏng xử lý lâu (5 giây)

async def time_consuming_functionality():
    await asyncio.sleep(5) # Ngủ 5s nhưng không làm đơ server
    return 'ok'

@router.post('/new')
def create_product(name: str = Form(...)):
    products.append(name)
    return products

# 3. Cập nhật endpoint này thành async
@router.get('/all')
async def get_all_products():
    # Ghi log
    log("MyAPI", "Call to get all products")
    
    # Gọi hàm xử lý lâu
    await time_consuming_functionality()
    
    data = " ".join(products)
    response = Response(content=data, media_type="text/plain")
    response.set_cookie(key="test_cookie", value="test_cookie_value")
    return response

@router.get('/withheader')
def get_products(
    response: Response,
    custom_header: Optional[List[str]] = Header(None),
    test_cookie: Optional[str] = Cookie(None)
):
    if custom_header:
        response.headers['custom_response_header'] = " and ".join(custom_header)
    return {
        'data': products,
        'custom_header': custom_header,
        'my_cookie': test_cookie
    }

@router.get('/{id}', responses={
    200: {"content": {"text/html": {"example": "<div>Product</div>"}}, "description": "Returns HTML"},
    404: {"content": {"text/plain": {"example": "Product not available"}}, "description": "Error message"}
})
def get_product(id: int):
    if id >= len(products) or id < 0:
        out = "Product not available"
        return PlainTextResponse(status_code=404, content=out, media_type="text/plain")
    
    product = products[id]
    out = f"""
    <head>
        <style>
        .product {{
            width: 500px;
            height: 30px;
            border: 2px inset green;
            background-color: lightblue;
            text-align: center;
        }}
        </style>
    </head>
    <div class="product">{product}</div>
    """
    return HTMLResponse(content=out, media_type="text/html")
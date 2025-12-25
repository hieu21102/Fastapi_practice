from fastapi import APIRouter, Depends, Request
from fastapi.param_functions import Depends as DependsParam # Tránh trùng tên
from custom_log import log

# Khởi tạo router với Dependency mức độ Router: 

router = APIRouter(
    prefix='/dependencies',
    tags=['dependencies'],
    dependencies=[Depends(log)] # Tự động ghi log cho toàn bộ router
)

# 1. Dependency cấp thấp: Trích xuất query parameters
def convert_params(request: Request, separator: str):
    query = []
    for key, value in request.query_params.items():
        query.append(f"{key} {separator} {value}")
    return query

# 2. Nested Dependency: convert_headers phụ thuộc vào convert_params
def convert_headers(
    request: Request, 
    separator: str = '--', 
    query = Depends(convert_params) # Lồng dependency tại đây
):
    out_headers = []
    for key, value in request.headers.items():
        out_headers.append(f"{key} {separator} {value}")
    return {
        "headers": out_headers,
        "query": query
    }

@router.get('')
def get_items(separator: str = '--', data = Depends(convert_headers)):
    return {
        'items': ['a', 'b', 'c'],
        'data': data
    }
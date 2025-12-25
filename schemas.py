from typing import List
from pydantic import BaseModel

# --- 1. Base Models ---
class ArticleBase(BaseModel):
    title: str
    content: str
    published: bool
    creator_id: int

# UserBase phải nằm TRƯỚC ArticleDisplay
class UserBase(BaseModel):
    username: str
    email: str
    password: str

# --- 2. Display Models ---
class ArticleDisplay(BaseModel):
    title: str
    content: str
    published: bool
    user: UserBase 
    class Config:
        from_attributes = True # Đã sửa từ orm_mode thành from_attributes

class UserDisplay(BaseModel):
    username: str
    email: str
    items: List[ArticleDisplay] = []
    class Config:
        from_attributes = True # Đã sửa từ orm_mode thành from_attributes

# --- 3. Product Model ---
class ProductBase(BaseModel):
    title: str
    description: str
    price: float
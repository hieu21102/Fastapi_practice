from sqlalchemy import Column
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy.sql.sqltypes import Integer, String, Boolean
from sqlalchemy.orm import relationship
from db.database import Base

# Bảng Người dùng
class DbUser(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    email = Column(String)
    password = Column(String)
    # Thiết lập quan hệ: User có nhiều items (articles)
    items = relationship('DbArticle', back_populates='user')

# Bảng Bài viết (Mới thêm)
class DbArticle(Base):
    __tablename__ = 'articles'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)
    published = Column(Boolean)
    # Khóa ngoại liên kết với bảng users
    user_id = Column(Integer, ForeignKey('users.id'))
    # Thiết lập quan hệ ngược lại: Article thuộc về một user
    user = relationship("DbUser", back_populates='items')
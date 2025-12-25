from sqlalchemy.orm.session import Session
from db.models import DbArticle
from schemas import ArticleBase
from fastapi import HTTPException, status
from exceptions import StoryException # Import exception vừa tạo

# 1. Tạo bài viết mới (Đã thêm logic kiểm tra StoryException)
def create_article(db: Session, request: ArticleBase):
    # Kiểm tra nội dung bắt đầu bằng cụm từ cấm
    if request.content.startswith('Once upon a time'):
        raise StoryException('No stories please')

    new_article = DbArticle(
        title = request.title,
        content = request.content,
        published = request.published,
        user_id = request.creator_id
    )
    db.add(new_article)
    db.commit()
    db.refresh(new_article)
    return new_article

# 2. Lấy tất cả bài viết
def get_all_articles(db: Session):
    return db.query(DbArticle).all()

# 3. Lấy 1 bài viết theo ID
def get_article(db: Session, id: int):
    article = db.query(DbArticle).filter(DbArticle.id == id).first()
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Article with id {id} not found")
    return article

# 4. Cập nhật bài viết
def update_article(db: Session, id: int, request: ArticleBase):
    article = db.query(DbArticle).filter(DbArticle.id == id)
    if not article.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Article with id {id} not found")
    
    article.update({
        DbArticle.title: request.title,
        DbArticle.content: request.content,
        DbArticle.published: request.published
    })
    db.commit()
    return 'ok'

# 5. Xóa bài viết
def delete_article(db: Session, id: int):
    article = db.query(DbArticle).filter(DbArticle.id == id).first()
    if not article:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Article with id {id} not found")
    
    db.delete(article)
    db.commit()
    return 'ok'
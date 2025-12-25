import time
from fastapi import FastAPI, Request, WebSocket
from fastapi.responses import JSONResponse, PlainTextResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException

# Import router
from router import blog_get, blog_post, user, article, product, file, dependencies
from templates import templates as templates_router
from auth import authentication
from db import models
from db.database import engine
from exceptions import StoryException
from custom_log import log
from client import html # Đảm bảo file client.py có biến html

app = FastAPI()

# Đăng ký các router
app.include_router(dependencies.router)
app.include_router(templates_router.router)
app.include_router(authentication.router)
app.include_router(file.router)
app.include_router(user.router)
app.include_router(article.router)
app.include_router(product.router)
app.include_router(blog_get.router)
app.include_router(blog_post.router)

# --- WebSocket Chat ---
clients = []

@app.get('/')
async def get():
    return HTMLResponse(html)

@app.websocket("/chat")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            for client in clients:
                await client.send_text(f"Message: {data}")
    except Exception:
        clients.remove(websocket)

# --- Exception Handlers ---
@app.exception_handler(HTTPException)
def custom_handler(request: Request, exc: HTTPException):
    return PlainTextResponse(str(exc), status_code=400)

# --- Middleware tính Duration ---
@app.middleware("http")
async def add_middleware(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    response.headers['duration'] = str(duration)
    return response

# Khởi tạo DB & Static Files
models.Base.metadata.create_all(engine)
app.mount('/files', StaticFiles(directory="files"), name='files')
app.mount('/templates/static', StaticFiles(directory="templates/static"), name="static")

origins = ['http://localhost:3000']
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
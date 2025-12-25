from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# 1. Test lấy tất cả bài viết
def test_get_all_blogs():
    response = client.get("/blog/all")
    assert response.status_code == 200

# 2. Test lỗi đăng nhập (Gửi thiếu username/password)
def test_auth_error():
    response = client.post("/token",
        data={"username": "", "password": ""}
    )
    access_token = response.json().get("access_token")
    assert access_token == None
    message = response.json().get("detail")[0].get("msg")
    assert message == "field required"

# 3. Test đăng nhập thành công
def test_auth_success():
    # Lưu ý: User "cat" / "cat" phải tồn tại trong DB thì test này mới qua
    response = client.post("/token",
        data={"username": "cat", "password": "cat"}
    )
    access_token = response.json().get("access_token")
    assert access_token != None # Phải có token trả về

# 4. Test đăng bài viết (Cần xác thực)
def test_post_article():
    # Bước 1: Đăng nhập lấy Token
    auth = client.post("/token",
        data={"username": "cat", "password": "cat"}
    )
    access_token = auth.json().get("access_token")
    assert access_token

    # Bước 2: Dùng Token để đăng bài
    response = client.post(
        "/article/",
        json={
            "title": "Test article",
            "content": "Test content",
            "published": True,
            "creator_id": 1
        },
        headers={
            "Authorization": "bearer " + access_token
        }
    )
    
    # Bước 3: Kiểm tra kết quả
    assert response.status_code == 200
    assert response.json().get("title") == "Test article"
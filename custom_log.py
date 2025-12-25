from fastapi.requests import Request

def log(tag="MyApp", message="no message", request: Request = None):
    with open("log.txt", mode="a+") as log_file:
        log_file.write(f"{tag}: {message}\n")
        if request:
            # Ghi lại URL mà người dùng vừa truy cập
            log_file.write(f"\t{request.url}\n")
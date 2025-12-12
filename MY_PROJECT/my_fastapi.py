from fastapi import FastAPI

# Tạo API instance

app = FastAPI()

# đi tạo API
# @app.get("/hello") # router định tuyến
# def read_root():
#     return {"message": "Hello world1!"}

# @app.get("/user/{user_id}") # user_id được sử dụng trong hàm bên dưới
# def get_user(user_id):
#     return {"user_id": user_id}

@app.get("/search") # user_id được sử dụng trong hàm bên dưới
def search_user(name, age=None): # age có giá trị mặc định rồi có thể k cần truyền age
    return {"name": name, "age": age}
# http://127.0.0.1:8000/search?name=hunglk&age=30

# uvicorn <tên_file>:<tên API instance>
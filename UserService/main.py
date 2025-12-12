from fastapi import FastAPI
from exception.error_handlers import init_error_handlers
from routers import users
from database import engine, Base

app = FastAPI()
init_error_handlers(app)

# tạo bảng khi chạy lần đầu
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        # chạy CREATE TABLE nếu chưa có
        await conn.run_sync(Base.metadata.create_all)

app.include_router(users.router)

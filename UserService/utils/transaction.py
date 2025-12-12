from functools import wraps
from sqlalchemy.ext.asyncio import AsyncSession

class DBUtils:

    # @staticmethod
    # def db_transaction(func):
    #     @wraps(func)
    #     async def wrapper(*args, **kwargs):
    #         db = kwargs.get("db")   # Lấy db của FastAPI inject vào
    #         if db is None:
    #             raise Exception("db is required but not provided")

    #         try:
    #             result = await func(*args, **kwargs)
    #             await db.commit()
    #             return result
    #         except Exception as e:
    #             print("Lỗi phải rollback:", e)
    #             await db.rollback()
    #             raise e

    #     return wrapper

    @staticmethod
    def db_transaction(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            db: AsyncSession = kwargs.get("db")
            if db is None:
                raise Exception("db is required but missing")

            try:
                result = await func(*args, **kwargs)
                await db.commit()
                return result
            except Exception as e:
                await db.rollback()
                print("Rollback transaction do lỗi:", e)
                raise e

        return wrapper
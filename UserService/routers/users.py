from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import User, UserProfile
from utils.transaction import DBUtils

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/")
@DBUtils.db_transaction
async def create_user(name: str, email: str, db: AsyncSession = Depends(get_db)):
    new_user = User(name=name, email=email)
    db.add(new_user)
    # await db.commit()
    # await db.refresh(new_user)
    return new_user


@router.get("/")
async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    return result.scalars().all()


@router.get("/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()


# @router.post("/test-transaction")
# async def test_transaction(db: AsyncSession = Depends(get_db)):
#     try:
#         # 1️⃣ Tạo user
#         user = User(name="Hung", email="hung@example.com")
#         db.add(user)
#         await db.flush()   # lấy user.id ngay lập tức

#         # 2️⃣ Tạo profile nhưng cố tình lỗi để rollback
#         profile = UserProfile(
#             user_id=user.id,
#             bio="test bio",
#             address="x" * 2000  # String(255) => cố tình làm lỗi
#         )
#         db.add(profile)

#         await db.commit()
#         return {"message": "Should never reach here"}

#     except Exception as e:
#         await db.rollback()
#         return {"rollback": True, "error": str(e)}

# @router.post("/test-transaction")
# @DBUtils.db_transaction
# async def test_transaction(db: AsyncSession = Depends(get_db)):
#     user = User(name="Hung2", email="hung12@example.com")
#     db.add(user)
#     profile = UserProfile(
#             user_id=user.id,
#             bio="test bio",
#             address="x" * 2000  # String(255) => cố tình làm lỗi
#         )
#     db.add(profile)
    
#     return {"status": "done"}

@router.post("/test-transaction")
@DBUtils.db_transaction
async def test_transaction(db: AsyncSession = Depends(get_db)):

    user = User(name="Hung", email="hung1@example.com")
    db.add(user)
    await db.flush()   # <--- cần flush để lấy user.id từ DB

    profile = UserProfile(
        user_id=user.id,   # <-- lúc này mới có ID
        bio="test bio",
        address="x" * 2000   # lỗi cố tình tạo
    )
    db.add(profile)

    return {"status": "done"}
    
    
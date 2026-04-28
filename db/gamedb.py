from sqlalchemy import BigInteger, Boolean, Column, Integer, select, func
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, declared_attr


engine = create_async_engine("sqlite+aiosqlite:///game.db")
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

class Base(DeclarativeBase):
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower() + "s"

class User(Base):
    user_id = Column(BigInteger, primary_key=True)
    score = Column(Integer, default=0)
    mode = Column(Boolean, default=False)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def update_score(user_id: int, points: int):
    async with async_session() as session:
        user = await session.get(User, user_id)
        if not user:
            user = User(user_id=user_id, score=0)
            session.add(user)
        user.score += points
        await session.commit()

async def get_user_score(user_id: int) -> int:
    async with async_session() as session:
        user = await session.get(User, user_id)
        return user.score if user else 0

async def get_leaderboard(limit: int = 10) -> list[dict]:
    async with async_session() as session:
        result = await session.execute(
            select(User.user_id, User.score)
            .order_by(User.score.desc())
            .limit(limit)
        )
        return [{"user_id": row.user_id, "score": row.score} for row in result.all()]

async def get_user_rank(user_id: int) -> int | None:
    async with async_session() as session:
        user = await session.get(User, user_id)
        if not user:
            return None
        result = await session.execute(
            select(func.count()).where(User.score > user.score)
        )
        return result.scalar() + 1

async def set_mode(user_id: int, mode: bool):
    async with async_session() as session:
        user = await session.get(User, user_id)
        if not user:
            user = User(user_id=user_id)
            session.add(user)
        user.mode = mode
        await session.commit()

async def get_mode(user_id: int) -> bool:
    async with async_session() as session:
        user = await session.get(User, user_id)
        return user.mode if user else False



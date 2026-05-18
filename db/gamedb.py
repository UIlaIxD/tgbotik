from sqlalchemy import Date, BigInteger, Boolean, Column, Integer, String, select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, declared_attr
from aiogram.types import Message
from datetime import date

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

async def update_score(message: Message, user_id: int, points: int, bet: int):
    async with async_session() as session:
        user = await session.get(User, user_id)
        if not user:
            user = User(user_id=user_id, score=0, mode=False)
            session.add(user)
        user.score += points
        await message.answer(f"Ставка: {bet}\nИтог игры: {points}\nОбщий счёт: {user.score}")
        await session.commit()

async def set_score(user_id: int, points: int):
    async with async_session() as session:
        user = await session.get(User, user_id)
        user.score = points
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


#                                DAILY_LIMITS


from sqlalchemy import Date, BigInteger, Column, Integer, String, select, func, and_
from datetime import date

class DailyPlays(Base):
    __tablename__ = "daily_plays"  # переопределяем, чтобы не было "daily_playss"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, nullable=False)
    game = Column(String, nullable=False)
    play_date = Column(Date, default=date.today)
    plays_count = Column(Integer, default=0)

async def get_daily_plays(user_id: int, game: str) -> int:
    """Сколько раз пользователь уже сыграл в эту игру сегодня"""
    today = date.today()
    async with async_session() as session:
        result = await session.execute(
            select(DailyPlays).where(
                and_(
                    DailyPlays.user_id == user_id,
                    DailyPlays.game == game,
                    DailyPlays.play_date == today
                )
            )
        )
        record = result.scalar_one_or_none()
        return record.plays_count if record else 0

async def increment_daily_plays(user_id: int, game: str):
    """+1 к счётчику дневных игр"""
    today = date.today()
    async with async_session() as session:
        result = await session.execute(
            select(DailyPlays).where(
                and_(
                    DailyPlays.user_id == user_id,
                    DailyPlays.game == game,
                    DailyPlays.play_date == today
                )
            )
        )
        record = result.scalar_one_or_none()
        if record:
            record.plays_count += 1
        else:
            record = DailyPlays(user_id=user_id, game=game, play_date=today, plays_count=1)
            session.add(record)
        await session.commit()

async def get_remaining_plays(user_id: int, game: str, limit: int = 3) -> int:
    """Сколько осталось игр на сегодня"""
    played = await get_daily_plays(user_id, game)
    return max(0, limit - played)


#                                CHECK_REGISTER


class BotUser(Base):
    __tablename__ = "bot_users"
    user_id = Column(BigInteger, primary_key=True)
    started = Column(Boolean, default=False)
    notified = Column(Boolean, default=False)  # получал ли рассылку

async def register_user(user_id: int):
    async with async_session() as session:
        user = await session.get(BotUser, user_id)
        if not user:
            user = BotUser(user_id=user_id, started=True)
            session.add(user)
        else:
            user.started = True
        await session.commit()

async def unregister_user(user_id: int):
    async with async_session() as session:
        user = await session.get(BotUser, user_id)
        if user:
            user.started = False
            await session.commit()

async def is_user_started(user_id: int) -> bool:
    async with async_session() as session:
        user = await session.get(BotUser, user_id)
        return user.started if user else False

async def get_all_users() -> list[int]:
    async with async_session() as session:
        result = await session.execute(select(BotUser.user_id).where(BotUser.started == True))
        return [row.user_id for row in result.all()]

async def mark_notified(user_id: int):
    async with async_session() as session:
        user = await session.get(BotUser, user_id)
        if user:
            user.notified = True
            await session.commit()


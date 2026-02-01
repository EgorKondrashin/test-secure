from sqlalchemy.ext.asyncio import AsyncSession

from src.database.db import async_session_maker

SessionLocal = async_session_maker
SessionType = AsyncSession

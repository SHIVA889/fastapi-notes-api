from collections.abc import AsyncGenerator
from app.core.exception import DatabaseError, AppError
from sqlalchemy.ext.asyncio import(
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
    
)
from sqlalchemy.exc import SQLAlchemyError
from app.core.config import get_settings

settings = get_settings()

# 1 - create engine
engine = create_async_engine(
    settings.database_url,
    echo=False,
    pool_pre_ping=True
)

# create session factoory 
SessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# create getdb
async def run_in_sessino(session_factory:async_sessionmaker[AsyncSession])->AsyncGenerator[AsyncSession, None]:
    session=session_factory()
    try:
        yield session
        await session.commit()
    except SQLAlchemyError as exc:
        await session.rollback()
        raise DatabaseError from exc
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()

async def get_db()->AsyncGenerator[AsyncSession, None]:
    async for session in run_in_sessino(SessionLocal):
        yield session




        

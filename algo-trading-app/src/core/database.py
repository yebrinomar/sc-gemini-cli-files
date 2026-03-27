from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, String, Float, DateTime, Enum
from src.core.models import OrderStatus, Side
import datetime

Base = declarative_base()

class OrderRecord(Base):
    __tablename__ = "orders"
    
    order_id = Column(String, primary_key=True)
    symbol = Column(String)
    side = Column(String)
    quantity = Column(Float)
    price = Column(Float)
    status = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# Use SQLite for local development, switch to postgresql+asyncpg for production
DATABASE_URL = "sqlite+aiosqlite:///trading.db"

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

from enum import Enum
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Side(str, Enum):
    BUY = "buy"
    SELL = "sell"

class OrderStatus(str, Enum):
    PENDING = "pending"
    FILLED = "filled"
    CANCELLED = "cancelled"
    REJECTED = "rejected"

class MarketEvent(BaseModel):
    symbol: str
    price: float
    high: Optional[float] = None
    low: Optional[float] = None
    timestamp: datetime
    volume: Optional[float] = None
    # Enhanced data for UI overlays
    sma: Optional[float] = None
    bb_upper: Optional[float] = None
    bb_lower: Optional[float] = None

class SignalEvent(BaseModel):
    symbol: str
    side: Side
    price: float
    atr: Optional[float] = None
    timestamp: datetime

class OrderEvent(BaseModel):
    order_id: str
    symbol: str
    side: Side
    quantity: float
    price: float
    status: OrderStatus
    timestamp: datetime

class SentimentEvent(BaseModel):
    score: float 
    summary: str
    timestamp: datetime

class PerformanceMetricsEvent(BaseModel):
    total_trades: int
    win_rate: float
    total_pnl: float
    max_drawdown: float
    timestamp: datetime

class AccountUpdateEvent(BaseModel):
    balance: float
    equity: float
    currency: str = "USD"
    timestamp: datetime

class CircuitBreakerEvent(BaseModel):
    is_active: bool
    reason: str
    timestamp: datetime

class OrderBookEvent(BaseModel):
    symbol: str
    bids: List[List[float]]
    asks: List[List[float]]
    timestamp: datetime

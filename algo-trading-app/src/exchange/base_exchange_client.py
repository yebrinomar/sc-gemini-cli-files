from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from src.core.models import OrderEvent, MarketEvent, OrderBookEvent
from datetime import datetime

class BaseExchangeClient(ABC):
    """
    Abstract base class for exchange interactions.
    Provides a standardized interface for fetching data and placing orders.
    """
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.connected = False

    @abstractmethod
    async def connect(self):
        """Establishes connection to the exchange."""
        pass

    @abstractmethod
    async def fetch_ohlcv(self, symbol: str, timeframe: str = '1m', limit: int = 100) -> List[List[float]]:
        """Fetches historical OHLCV data for a symbol."""
        pass

    @abstractmethod
    async def fetch_order_book(self, symbol: str, depth: int = 10) -> OrderBookEvent:
        """Fetches the order book for a symbol."""
        pass

    @abstractmethod
    async def fetch_ticker(self, symbol: str) -> Dict[str, Any]:
        """Fetches ticker information (e.g., current price, high, low)."""
        pass

    @abstractmethod
    async def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> OrderEvent:
        """Places an order on the exchange."""
        pass

    @abstractmethod
    async def get_account_balance(self) -> Dict[str, Any]:
        """Fetches account balance information."""
        pass

    async def close(self):
        """Closes connection to the exchange."""
        self.connected = False

import ccxt
import asyncio
from datetime import datetime
from typing import List, Dict, Any, Optional
from src.core.models import OrderEvent, MarketEvent, OrderBookEvent
from src.exchange.base_exchange_client import BaseExchangeClient
from dotenv import load_dotenv
import os

# Load environment variables for API keys
load_dotenv()

class CCXTExchangeClient(BaseExchangeClient):
    """
    Exchange client implementation using the CCXT library for real exchanges.
    """
    def __init__(self, exchange_id: str, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        super().__init__(api_key, api_secret)
        self.exchange_id = exchange_id
        self.exchange = None

        try:
            self.exchange = getattr(ccxt, exchange_id)({
                'apiKey': self.api_key,
                'secret': self.api_secret,
                # Add other ccxt configuration if needed (e.g., sandbox mode, URLs)
            })
        except AttributeError:
            raise ValueError(f"Exchange '{exchange_id}' not found in ccxt. Please check the name.")
        except Exception as e:
            raise RuntimeError(f"Failed to initialize CCXT exchange {exchange_id}: {e}")

    async def connect(self):
        """Establishes connection to the exchange using CCXT."""
        if self.exchange:
            try:
                # Test connection by fetching markets (or balance for authenticated)
                await self.exchange.load_markets()
                if self.api_key and self.api_secret:
                    await self.exchange.fetch_balance() # Test authentication
                self.connected = True
                print(f"[CCXTExchange] Connected to {self.exchange_id}.")
            except ccxt.AuthenticationError as e:
                print(f"[CCXTExchange] Authentication Error: {e}. Please check your API keys.")
                self.connected = False
            except ccxt.NetworkError as e:
                print(f"[CCXTExchange] Network Error: {e}. Please check your connection.")
                self.connected = False
            except Exception as e:
                print(f"[CCXTExchange] Unexpected error connecting to {self.exchange_id}: {e}")
                self.connected = False
        else:
            print(f"[CCXTExchange] Exchange client not initialized for {self.exchange_id}.")
            self.connected = False

    async def fetch_ohlcv(self, symbol: str, timeframe: str = '1m', limit: int = 100) -> List[List[float]]:
        """Fetches historical OHLCV data for a symbol using CCXT."""
        if not self.connected or not self.exchange: return []
        try:
            ohlcv = await self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
            return ohlcv
        except Exception as e:
            print(f"[CCXTExchange] Error fetching OHLCV for {symbol}: {e}")
            return []

    async def fetch_order_book(self, symbol: str, depth: int = 10) -> OrderBookEvent:
        """Fetches the order book for a symbol using CCXT."""
        if not self.connected or not self.exchange: return OrderBookEvent(symbol=symbol, bids=[], asks=[], timestamp=datetime.now())
        try:
            order_book = await self.exchange.fetch_order_book(symbol, limit=depth)
            # CCXT returns bids/asks as [[price, volume], ...]
            return OrderBookEvent(
                symbol=symbol,
                bids=order_book['bids'],
                asks=order_book['asks'],
                timestamp=datetime.fromtimestamp(order_book['timestamp'] / 1000) if order_book.get('timestamp') else datetime.now()
            )
        except Exception as e:
            print(f"[CCXTExchange] Error fetching order book for {symbol}: {e}")
            return OrderBookEvent(symbol=symbol, bids=[], asks=[], timestamp=datetime.now())

    async def fetch_ticker(self, symbol: str) -> Dict[str, Any]:
        """Fetches ticker information using CCXT."""
        if not self.connected or not self.exchange: return {}
        try:
            ticker = await self.exchange.fetch_ticker(symbol)
            return ticker
        except Exception as e:
            print(f"[CCXTExchange] Error fetching ticker for {symbol}: {e}")
            return {}

    async def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> OrderEvent:
        """Places an order on the exchange using CCXT."""
        if not self.connected or not self.exchange: return OrderEvent(order_id="error", symbol=symbol, side=Side.BUY, quantity=0, price=0, status=OrderStatus.REJECTED, timestamp=datetime.now())
        try:
            order = await self.exchange.create_order(symbol, order_type, side, quantity, price)
            # CCXT returns order details, map them to our OrderEvent model
            return OrderEvent(
                order_id=order['id'],
                symbol=order['symbol'],
                side=Side(order['side']),
                quantity=order['amount'],
                price=order['price'], # This might be None for market orders
                status=OrderStatus(order['status']), # Needs mapping from ccxt status to our Enum
                timestamp=datetime.fromtimestamp(order['timestamp'] / 1000) if order.get('timestamp') else datetime.now()
            )
        except Exception as e:
            print(f"[CCXTExchange] Error placing order for {symbol}: {e}")
            return OrderEvent(order_id="error", symbol=symbol, side=Side.BUY, quantity=0, price=0, status=OrderStatus.REJECTED, timestamp=datetime.now())

    async def get_account_balance(self) -> Dict[str, Any]:
        """Fetches account balance using CCXT."""
        if not self.connected or not self.exchange: return {}
        try:
            balance = await self.exchange.fetch_balance()
            # CCXT balance structure is nested, we might want to flatten it or return specific keys
            return balance # Return raw balance for now
        except Exception as e:
            print(f"[CCXTExchange] Error fetching balance: {e}")
            return {}

    async def close(self):
        """Closes connection to the exchange."""
        if self.exchange:
            await self.exchange.close()
        self.connected = False
        print(f"[CCXTExchange] Disconnected from {self.exchange_id}.")

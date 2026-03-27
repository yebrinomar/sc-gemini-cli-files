import asyncio
import random
from datetime import datetime, timedelta
from src.core.models import OrderEvent, MarketEvent, OrderBookEvent
from src.exchange.base_exchange_client import BaseExchangeClient
from typing import List, Dict, Any, Optional

class MockExchangeClient(BaseExchangeClient):
    """
    A mock exchange client for simulation and testing purposes.
    It simulates price movements and order book fluctuations.
    """
    def __init__(self, symbol: str = "BTC/USD", initial_price: float = 50000.0, volatility: float = 0.005, refresh_rate: float = 0.5):
        super().__init__()
        self.symbol = symbol
        self.price = initial_price
        self.volatility = volatility # Percentage change per tick
        self.refresh_rate = refresh_rate # Seconds between ticks
        self._stop_simulation = False
        self.order_counter = 0

    async def connect(self):
        print(f"[MockExchange] Connecting to {self.symbol}...")
        self.connected = True
        print("[MockExchange] Connected.")
        # Simulate starting the feed
        asyncio.create_task(self._simulate_feed())
        asyncio.create_task(self._simulate_order_book())

    async def _simulate_feed(self):
        while self.connected and not self._stop_simulation:
            change = random.uniform(-self.price * self.volatility, self.price * self.volatility)
            self.price += change
            self.price = max(1.0, self.price) # Ensure price stays positive

            event = MarketEvent(
                symbol=self.symbol,
                price=round(self.price, 2),
                high=round(self.price * (1 + random.uniform(0, 0.005)), 2),
                low=round(self.price * (1 - random.uniform(0, 0.005)), 2),
                timestamp=datetime.now(),
                volume=random.uniform(0.1, 10.0)
            )
            await event_bus.publish(event)
            await asyncio.sleep(self.refresh_rate)
    
    async def _simulate_order_book(self):
        while self.connected and not self._stop_simulation:
            bids = []
            asks = []
            mid = self.price
            
            # Generate bids
            for i in range(5):
                price = round(mid - (i + 1) * (mid * 0.0001), 2)
                volume = round(random.uniform(0.5, 5.0), 2)
                bids.append([price, volume])
            
            # Generate asks
            for i in range(5):
                price = round(mid + (i + 1) * (mid * 0.0001), 2)
                volume = round(random.uniform(0.5, 5.0), 2)
                asks.append([price, volume])
            
            lob_event = OrderBookEvent(
                symbol=self.symbol,
                bids=bids,
                asks=asks,
                timestamp=datetime.now()
            )
            await event_bus.publish(lob_event)
            await asyncio.sleep(self.refresh_rate * 0.5) # Update LOB slightly faster

    async def fetch_ohlcv(self, symbol: str, timeframe: str = '1m', limit: int = 100) -> List[List[float]]:
        """Mock OHLCV data."""
        if symbol != self.symbol: return []
        
        data = []
        current_price = self.price
        for i in range(limit):
            open_price = current_price * (1 + random.uniform(-self.volatility*2, self.volatility*2))
            close_price = open_price * (1 + random.uniform(-self.volatility*2, self.volatility*2))
            high_price = max(open_price, close_price) * (1 + random.uniform(0, 0.005))
            low_price = min(open_price, close_price) * (1 - random.uniform(0, 0.005))
            timestamp = (datetime.now() - timedelta(seconds=(limit-i)*60)).timestamp() * 1000 # Mock timestamps
            data.append([int(timestamp), open_price, high_price, low_price, close_price, random.uniform(1, 100)])
            current_price = close_price
        return data

    async def fetch_order_book(self, symbol: str, depth: int = 10) -> OrderBookEvent:
        """Mock Order Book data."""
        if symbol != self.symbol: return OrderBookEvent(symbol=symbol, bids=[], asks=[], timestamp=datetime.now())
        
        bids = []
        asks = []
        mid = self.price
        
        for i in range(depth):
            bid_p = round(mid - (i + 1) * (mid * 0.0001), 2)
            bid_v = round(random.uniform(0.5, 5.0), 2)
            bids.append([bid_p, bid_v])
            
            ask_p = round(mid + (i + 1) * (mid * 0.0001), 2)
            ask_v = round(random.uniform(0.5, 5.0), 2)
            asks.append([ask_p, ask_v])

        return OrderBookEvent(
            symbol=symbol,
            bids=bids,
            asks=asks,
            timestamp=datetime.now()
        )

    async def fetch_ticker(self, symbol: str) -> Dict[str, Any]:
        """Mock Ticker data."""
        if symbol != self.symbol: return {}
        
        return {
            "symbol": symbol,
            "last": round(self.price, 2),
            "high": round(self.price * (1 + random.uniform(0, 0.005)), 2),
            "low": round(self.price * (1 - random.uniform(0, 0.005)), 2),
            "timestamp": datetime.now().timestamp() * 1000
        }

    async def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> OrderEvent:
        """Mock order placement."""
        if symbol != self.symbol: return OrderEvent(order_id="mock_error", symbol=symbol, side=Side.BUY, quantity=0, price=0, status=OrderStatus.REJECTED, timestamp=datetime.now())
        
        self.order_counter += 1
        order_id = f"mock_ord_{self.order_counter}"
        filled_price = price if price else self.price # Assume limit order matches or market order at current price
        
        # Simulate minimal delay
        await asyncio.sleep(0.05) 
        
        order = OrderEvent(
            order_id=order_id,
            symbol=symbol,
            side=Side(side),
            quantity=quantity,
            price=filled_price,
            status=OrderStatus.FILLED,
            timestamp=datetime.now()
        )
        print(f"[MockExchange] Order placed & FILLED: {order.order_id} {order.side} {order.quantity} {order.symbol} at {order.price}")
        return order

    async def get_account_balance(self) -> Dict[str, Any]:
        """Mock account balance."""
        # Simulate some balance
        return {"total_equity": 10000.0, "free_margin": 9000.0, "currency": "USD"}

    async def close(self):
        print("[MockExchange] Disconnecting...")
        self._stop_simulation = True
        self.connected = False
        print("[MockExchange] Disconnected.")

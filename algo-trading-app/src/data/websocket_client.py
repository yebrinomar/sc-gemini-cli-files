import asyncio
import random
import pandas as pd
from datetime import datetime
from src.core.models import MarketEvent
from src.core.event_bus import event_bus
from src.core.indicators import calculate_bollinger_bands

class MockMarketData:
    def __init__(self, symbol: str = "BTC/USDT"):
        self.symbol = symbol
        self.price = 50000.0
        # Initialize with dtypes to avoid FutureWarning
        self.history = pd.DataFrame({
            'price': pd.Series(dtype='float')
        })
        self.interval = 1.0 # Default 1s

    async def start_feed(self):
        """Simulates real-time market data with enriched technical indicators."""
        while True:
            change = random.uniform(-15, 15)
            prev_price = self.price
            self.price += change
            
            new_row = pd.DataFrame({'price': [self.price]}, index=[datetime.now()])
            
            if self.history.empty:
                self.history = new_row
            else:
                self.history = pd.concat([self.history, new_row]).tail(50)
            
            # Calculate indicators
            sma = None
            upper, lower = None, None
            if len(self.history) >= 20:
                sma = self.history['price'].rolling(window=20).mean().iloc[-1]
                u, m, l = calculate_bollinger_bands(self.history['price'])
                upper, lower = u.iloc[-1], l.iloc[-1]

            event = MarketEvent(
                symbol=self.symbol,
                price=round(self.price, 2),
                high=round(max(prev_price, self.price) + random.uniform(0, 5), 2),
                low=round(min(prev_price, self.price) - random.uniform(0, 5), 2),
                timestamp=datetime.now(),
                volume=random.uniform(0.1, 1.0),
                sma=round(sma, 2) if sma else None,
                bb_upper=round(upper, 2) if upper else None,
                bb_lower=round(lower, 2) if lower else None
            )
            
            await event_bus.publish(event)
            await asyncio.sleep(self.interval)

    def set_interval(self, seconds: float):
        self.interval = seconds

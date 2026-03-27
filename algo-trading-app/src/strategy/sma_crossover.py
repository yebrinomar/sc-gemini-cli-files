import asyncio
from datetime import datetime
from src.core.models import MarketEvent, SignalEvent, Side
from src.strategy.base_strategy import BaseStrategy

class SMACrossover(BaseStrategy):
    def __init__(self, name: str, short_window: int = 5, long_window: int = 15):
        super().__init__(name)
        self.short_window = short_window
        self.long_window = long_window
        self.prices = []

    async def on_market_data(self, event: MarketEvent):
        """Processes market data and generates signals using SMA crossover."""
        self.prices.append(event.price)
        if len(self.prices) > self.long_window:
            self.prices.pop(0)

        if len(self.prices) == self.long_window:
            short_sma = sum(self.prices[-self.short_window:]) / self.short_window
            long_sma = sum(self.prices) / self.long_window
            
            # Very simple logic for demonstration
            if short_sma > long_sma:
                # Signal: Price is trending up
                signal = SignalEvent(
                    symbol=event.symbol,
                    side=Side.BUY,
                    price=event.price,
                    timestamp=datetime.now()
                )
                print(f"Strategy: {self.name} generated BUY signal for {event.symbol} at {event.price}")
                await self.emit_signal(signal)
            elif short_sma < long_sma:
                # Signal: Price is trending down
                signal = SignalEvent(
                    symbol=event.symbol,
                    side=Side.SELL,
                    price=event.price,
                    timestamp=datetime.now()
                )
                print(f"Strategy: {self.name} generated SELL signal for {event.symbol} at {event.price}")
                await self.emit_signal(signal)

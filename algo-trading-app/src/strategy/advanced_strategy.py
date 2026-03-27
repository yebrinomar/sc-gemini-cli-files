import pandas as pd
from datetime import datetime
from src.core.models import MarketEvent, SignalEvent, Side, SentimentEvent
from src.strategy.base_strategy import BaseStrategy
from src.core.indicators import calculate_rsi, calculate_macd, calculate_bollinger_bands
from src.core.event_bus import event_bus

class AdvancedVolatilityStrategy(BaseStrategy):
    def __init__(self, name: str):
        super().__init__(name)
        self.data = pd.DataFrame(columns=['price'])
        self.lookback = 30 # Minimum required data points
        self.current_sentiment = 0.0
        event_bus.subscribe(SentimentEvent, self.on_sentiment)

    async def on_sentiment(self, event: SentimentEvent):
        self.current_sentiment = event.score

    async def on_market_data(self, event: MarketEvent):
        """Processes market data using MACD, RSI, and Bollinger Bands."""
        # Clean concat to avoid future warnings
        new_row = pd.DataFrame({'price': [event.price]}, index=[event.timestamp])
        if self.data.empty:
            self.data = new_row
        else:
            self.data = pd.concat([self.data, new_row])

        if len(self.data) > self.lookback:
            # We only work with the necessary window to keep performance high
            df = self.data.tail(self.lookback).copy()
            prices = df['price']

            # Calculate indicators
            rsi = calculate_rsi(prices).iloc[-1]
            macd, macd_signal = calculate_macd(prices)
            upper, middle, lower = calculate_bollinger_bands(prices)
            
            curr_price = prices.iloc[-1]
            curr_macd = macd.iloc[-1]
            curr_sig = macd_signal.iloc[-1]
            curr_lower = lower.iloc[-1]
            curr_upper = upper.iloc[-1]

            # Strategy Logic with Sentiment Filter
            if curr_price <= curr_lower and rsi < 40 and curr_macd > curr_sig:
                if self.current_sentiment >= -0.1: # Don't buy in panic
                    signal = SignalEvent(
                        symbol=event.symbol,
                        side=Side.BUY,
                        price=event.price,
                        timestamp=datetime.now()
                    )
                    print(f"Strategy: {self.name} | [BB-Lower + MACD + RSI | Sentiment: {self.current_sentiment}] | BUY {event.symbol}")
                    await self.emit_signal(signal)

            elif curr_price >= curr_upper and rsi > 60 and curr_macd < curr_sig:
                if self.current_sentiment <= 0.1: # Don't sell in euphoria
                    signal = SignalEvent(
                        symbol=event.symbol,
                        side=Side.SELL,
                        price=event.price,
                        timestamp=datetime.now()
                    )
                    print(f"Strategy: {self.name} | [BB-Upper + MACD + RSI | Sentiment: {self.current_sentiment}] | SELL {event.symbol}")
                    await self.emit_signal(signal)

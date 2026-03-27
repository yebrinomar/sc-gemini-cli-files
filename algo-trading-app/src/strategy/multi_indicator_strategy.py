import pandas as pd
import numpy as np
from datetime import datetime
from src.core.models import MarketEvent, SignalEvent, Side
from src.strategy.base_strategy import BaseStrategy

class MultiIndicatorStrategy(BaseStrategy):
    def __init__(self, name: str, rsi_period: int = 14, macd_fast: int = 12, macd_slow: int = 26, macd_signal: int = 9):
        super().__init__(name)
        self.rsi_period = rsi_period
        self.macd_fast = macd_fast
        self.macd_slow = macd_slow
        self.macd_signal = macd_signal
        self.data = pd.DataFrame(columns=['price'])

    def calculate_rsi(self, series, period=14):
        delta = series.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        return 100 - (100 / (1 + rs))

    def calculate_macd(self, series, fast=12, slow=26, signal=9):
        exp1 = series.ewm(span=fast, adjust=False).mean()
        exp2 = series.ewm(span=slow, adjust=False).mean()
        macd = exp1 - exp2
        signal_line = macd.ewm(span=signal, adjust=False).mean()
        return macd, signal_line

    async def on_market_data(self, event: MarketEvent):
        """Processes market data using MACD and RSI."""
        # Append new price
        new_row = pd.DataFrame({'price': [event.price]}, index=[event.timestamp])
        self.data = pd.concat([self.data, new_row])

        # We need enough data
        if len(self.data) > self.macd_slow + self.macd_signal:
            # Calculate Indicators
            prices = self.data['price']
            rsi = self.calculate_rsi(prices, self.rsi_period).iloc[-1]
            macd, macd_signal = self.calculate_macd(prices, self.macd_fast, self.macd_slow, self.macd_signal)
            
            curr_macd = macd.iloc[-1]
            curr_signal = macd_signal.iloc[-1]
            prev_macd = macd.iloc[-2]
            prev_signal = macd_signal.iloc[-2]

            # Strategy Logic:
            # BUY if MACD crosses above Signal AND RSI < 70 (not overbought)
            if prev_macd < prev_signal and curr_macd > curr_signal and rsi < 70:
                signal = SignalEvent(
                    symbol=event.symbol,
                    side=Side.BUY,
                    price=event.price,
                    timestamp=datetime.now()
                )
                print(f"Strategy: {self.name} | MACD Bullish Cross | RSI: {rsi:.2f} | BUY {event.symbol}")
                await self.emit_signal(signal)

            # SELL if MACD crosses below Signal AND RSI > 30 (not oversold)
            elif prev_macd > prev_signal and curr_macd < curr_signal and rsi > 30:
                signal = SignalEvent(
                    symbol=event.symbol,
                    side=Side.SELL,
                    price=event.price,
                    timestamp=datetime.now()
                )
                print(f"Strategy: {self.name} | MACD Bearish Cross | RSI: {rsi:.2f} | SELL {event.symbol}")
                await self.emit_signal(signal)

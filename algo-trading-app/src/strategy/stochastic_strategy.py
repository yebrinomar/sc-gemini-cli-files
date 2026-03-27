import pandas as pd
from datetime import datetime
from src.core.models import MarketEvent, SignalEvent, Side, SentimentEvent
from src.strategy.base_strategy import BaseStrategy
from src.core.indicators import calculate_stochastic
from src.core.event_bus import event_bus

class StochasticStrategy(BaseStrategy):
    """
    Arbitrage-style Mean Reversion strategy.
    Enters BUY when oversold (%K < 20) and exits/SELL when overbought (%K > 80).
    Uses Global Sentiment as a mandatory filter.
    """
    def __init__(self, name: str):
        super().__init__(name)
        self.data = pd.DataFrame({
            'price': pd.Series(dtype='float'),
            'high': pd.Series(dtype='float'),
            'low': pd.Series(dtype='float')
        })
        self.lookback = 30
        self.current_sentiment = 0.0
        
        # Subscribe to global sentiment
        event_bus.subscribe(SentimentEvent, self.on_sentiment)

    async def on_sentiment(self, event: SentimentEvent):
        self.current_sentiment = event.score

    async def on_market_data(self, event: MarketEvent):
        new_row = pd.DataFrame({
            'price': [event.price],
            'high': [event.high or event.price],
            'low': [event.low or event.price]
        }, index=[event.timestamp])
        
        if self.data.empty:
            self.data = new_row
        else:
            self.data = pd.concat([self.data, new_row])

        if len(self.data) > self.lookback:
            df = self.data.tail(self.lookback).copy()
            
            # Calculate Stochastic
            pk, pd_series = calculate_stochastic(df['high'], df['low'], df['price'])
            
            curr_k = pk.iloc[-1]
            prev_k = pk.iloc[-2]
            curr_d = pd_series.iloc[-1]

            # 1. SENTIMENT FILTER: Only BUY if sentiment is positive or neutral
            # Only SELL if sentiment is negative or neutral
            
            # BUY Signal: %K crosses above %D in Oversold territory (< 20)
            if prev_k < curr_d and curr_k > curr_d and curr_k < 20:
                if self.current_sentiment >= -0.2: # Not extremely bearish
                    signal = SignalEvent(
                        symbol=event.symbol,
                        side=Side.BUY,
                        price=event.price,
                        timestamp=datetime.now()
                    )
                    print(f"Strategy: {self.name} | [Oversold Reversion | Sentiment: {self.current_sentiment}] | BUY {event.symbol}")
                    await self.emit_signal(signal)

            # SELL Signal: %K crosses below %D in Overbought territory (> 80)
            elif prev_k > curr_d and curr_k < curr_d and curr_k > 80:
                if self.current_sentiment <= 0.2: # Not extremely bullish
                    signal = SignalEvent(
                        symbol=event.symbol,
                        side=Side.SELL,
                        price=event.price,
                        timestamp=datetime.now()
                    )
                    print(f"Strategy: {self.name} | [Overbought Reversion | Sentiment: {self.current_sentiment}] | SELL {event.symbol}")
                    await self.emit_signal(signal)

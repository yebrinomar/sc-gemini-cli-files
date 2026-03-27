import pandas as pd
from datetime import datetime
from src.core.models import MarketEvent, SignalEvent, Side, SentimentEvent
from src.strategy.base_strategy import BaseStrategy
from src.core.indicators import calculate_adx, calculate_macd, calculate_atr
from src.core.event_bus import event_bus

class TrendStrengthStrategy(BaseStrategy):
    """
    Advanced strategy that filters for strong trends using ADX.
    Only enters trades when ADX > 25 (strong trend).
    """
    def __init__(self, name: str):
        super().__init__(name)
        self.data = pd.DataFrame(columns=['price', 'high', 'low'])
        self.lookback = 40
        self.current_sentiment = 0.0
        event_bus.subscribe(SentimentEvent, self.on_sentiment)

    async def on_sentiment(self, event: SentimentEvent):
        self.current_sentiment = event.score

    async def on_market_data(self, event: MarketEvent):
        new_row = pd.DataFrame({
            'price': [event.price],
            'high': [event.high],
            'low': [event.low]
        }, index=[event.timestamp])
        
        if self.data.empty:
            self.data = new_row
        else:
            self.data = pd.concat([self.data, new_row])

        if len(self.data) > self.lookback:
            df = self.data.tail(self.lookback).copy()
            
            # Calculate Indicators
            adx, plus_di, minus_di = calculate_adx(df['high'], df['low'], df['price'])
            macd, macd_sig = calculate_macd(df['price'])
            atr = calculate_atr(df['high'], df['low'], df['price'])

            curr_adx = adx.iloc[-1]
            curr_plus = plus_di.iloc[-1]
            curr_minus = minus_di.iloc[-1]
            curr_macd = macd.iloc[-1]
            curr_sig = macd_sig.iloc[-1]
            
            # 1. TREND FILTER: ADX > 25 indicates a strong trend
            if curr_adx > 25:
                # 2. DIRECTION + SENTIMENT
                if curr_plus > curr_minus and curr_macd > curr_sig:
                    if self.current_sentiment >= -0.3: # Allow Buy if not extreme bearish
                        signal = SignalEvent(
                            symbol=event.symbol,
                            side=Side.BUY,
                            price=event.price,
                            timestamp=datetime.now()
                        )
                        print(f"Strategy: {self.name} | [TREND-UP | ADX: {curr_adx:.1f} | Sentiment: {self.current_sentiment}] | BUY {event.symbol}")
                        await self.emit_signal(signal)
                
                elif curr_minus > curr_plus and curr_macd < curr_sig:
                    if self.current_sentiment <= 0.3: # Allow Sell if not extreme bullish
                        signal = SignalEvent(
                            symbol=event.symbol,
                            side=Side.SELL,
                            price=event.price,
                            timestamp=datetime.now()
                        )
                        print(f"Strategy: {self.name} | [TREND-DOWN | ADX: {curr_adx:.1f} | Sentiment: {self.current_sentiment}] | SELL {event.symbol}")
                        await self.emit_signal(signal)
            else:
                # print(f"Strategy: {self.name} | Market Sideways (ADX: {curr_adx:.1f}) | Skipping")
                pass

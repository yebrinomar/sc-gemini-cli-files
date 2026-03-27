import pandas as pd
from datetime import datetime
from src.core.models import MarketEvent, SignalEvent, Side, SentimentEvent
from src.strategy.base_strategy import BaseStrategy
from src.core.indicators import calculate_adx, calculate_macd
from src.core.event_bus import event_bus

class ADXTrendStrategy(BaseStrategy):
    def __init__(self, name: str):
        super().__init__(name)
        self.data = pd.DataFrame({
            'price': pd.Series(dtype='float'),
            'high': pd.Series(dtype='float'),
            'low': pd.Series(dtype='float')
        })
        self.lookback = 40
        self.current_sentiment = 0.0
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
            adx, plus_di, minus_di = calculate_adx(df['high'], df['low'], df['price'])
            macd, macd_sig = calculate_macd(df['price'])

            curr_adx = adx.iloc[-1]
            if curr_adx > 25:
                if plus_di.iloc[-1] > minus_di.iloc[-1] and macd.iloc[-1] > macd_sig.iloc[-1]:
                    if self.current_sentiment >= -0.2:
                        await self.emit_signal(SignalEvent(
                            symbol=event.symbol, side=Side.BUY, price=event.price, timestamp=datetime.now()
                        ))
                elif minus_di.iloc[-1] > plus_di.iloc[-1] and macd.iloc[-1] < macd_sig.iloc[-1]:
                    if self.current_sentiment <= 0.2:
                        await self.emit_signal(SignalEvent(
                            symbol=event.symbol, side=Side.SELL, price=event.price, timestamp=datetime.now()
                        ))

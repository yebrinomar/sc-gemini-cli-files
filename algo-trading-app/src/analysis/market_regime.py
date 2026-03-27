from enum import Enum
from typing import Optional
import pandas as pd
from src.core.models import MarketEvent, OrderBookEvent, Side
from src.core.indicators import calculate_atr, calculate_adx, calculate_bollinger_bands, calculate_ema

class MarketRegimeType(Enum):
    TRENDING_BULL = "Trending Bullish"
    TRENDING_BEAR = "Trending Bearish"
    RANGING_LOW_VOL = "Ranging (Low Volatility)"
    RANGING_HIGH_VOL = "Ranging (High Volatility)"
    BREAKOUT = "Potential Breakout"
    UNKNOWN = "Unknown"

class MarketRegimeAnalyzer:
    """
    Analyzes market conditions to classify the current regime.
    Used by the Strategy Orchestrator to enable/disable specific strategies.
    """
    def __init__(self, adx_period=14, lookback=50):
        self.adx_period = adx_period
        self.lookback = lookback
        self.data = pd.DataFrame(columns=['high', 'low', 'close'])
        self.current_regime = MarketRegimeType.UNKNOWN

    def update(self, event: MarketEvent) -> MarketRegimeType:
        # Append data
        new_row = pd.DataFrame({
            'high': [event.high or event.price],
            'low': [event.low or event.price],
            'close': [event.price]
        }, index=[event.timestamp])
        
        if self.data.empty:
            self.data = new_row
        else:
            self.data = pd.concat([self.data, new_row])
            
        if len(self.data) < self.lookback:
            return MarketRegimeType.UNKNOWN

        # Calculate metrics using tail of data
        df = self.data.tail(self.lookback + 5).copy()
        
        # 1. Trend Strength (ADX)
        adx, plus_di, minus_di = calculate_adx(df['high'], df['low'], df['close'], self.adx_period)
        curr_adx = adx.iloc[-1]
        
        # 2. Trend Direction (EMA/DI)
        ema50 = calculate_ema(df['close'], 50).iloc[-1]
        curr_price = df['close'].iloc[-1]
        bullish_bias = curr_price > ema50
        
        # 3. Volatility (Bollinger Band Width)
        upper, middle, lower = calculate_bollinger_bands(df['close'], period=20)
        curr_width = (upper.iloc[-1] - lower.iloc[-1]) / middle.iloc[-1]
        
        # 4. Regime Classification Logic
        # ------------------------------------------------
        
        # High Trend Strength
        if curr_adx > 25:
            if bullish_bias and (plus_di.iloc[-1] > minus_di.iloc[-1]):
                self.current_regime = MarketRegimeType.TRENDING_BULL
            elif not bullish_bias and (minus_di.iloc[-1] > plus_di.iloc[-1]):
                self.current_regime = MarketRegimeType.TRENDING_BEAR
            else:
                self.current_regime = MarketRegimeType.RANGING_HIGH_VOL
                
        # Low Trend Strength (Ranging)
        else:
            # Check for Breakout (Volatility Explosion)
            # Compare current width to recent average width
            avg_width = ((upper - lower) / middle).rolling(window=20).mean().iloc[-1]
            
            if curr_width > (avg_width * 1.5):
                self.current_regime = MarketRegimeType.BREAKOUT
            elif curr_width < (avg_width * 0.8):
                self.current_regime = MarketRegimeType.RANGING_LOW_VOL
            else:
                self.current_regime = MarketRegimeType.RANGING_HIGH_VOL

        return self.current_regime

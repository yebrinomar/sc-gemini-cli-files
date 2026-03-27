import pandas as pd

class PatternRecognizer:
    """
    Identifies classic Japanese Candlestick patterns to confirm market sentiment.
    """

    @staticmethod
    def is_bullish_engulfing(open_p, close_p, prev_open, prev_close) -> bool:
        """
        Prev candle was red, current is green and fully engulfs the previous body.
        """
        # Previous candle red?
        if not (prev_close < prev_open):
            return False
        # Current candle green?
        if not (close_p > open_p):
            return False
        # Engulfing body?
        return (open_p <= prev_close) and (close_p >= prev_open)

    @staticmethod
    def is_bearish_engulfing(open_p, close_p, prev_open, prev_close) -> bool:
        """
        Prev candle was green, current is red and fully engulfs the previous body.
        """
        # Previous candle green?
        if not (prev_close > prev_open):
            return False
        # Current candle red?
        if not (close_p < open_p):
            return False
        # Engulfing body?
        return (open_p >= prev_close) and (close_p <= prev_open)

    @staticmethod
    def is_hammer(open_p, close_p, high, low) -> bool:
        """
        Small body at top, long lower shadow (2x body), little/no upper shadow.
        Bullish reversal signal.
        """
        body = abs(close_p - open_p)
        lower_shadow = min(open_p, close_p) - low
        upper_shadow = high - max(open_p, close_p)
        
        return (lower_shadow >= 2 * body) and (upper_shadow <= body * 0.5)

    @staticmethod
    def is_shooting_star(open_p, close_p, high, low) -> bool:
        """
        Small body at bottom, long upper shadow (2x body), little/no lower shadow.
        Bearish reversal signal.
        """
        body = abs(close_p - open_p)
        upper_shadow = high - max(open_p, close_p)
        lower_shadow = min(open_p, close_p) - low
        
        return (upper_shadow >= 2 * body) and (lower_shadow <= body * 0.5)

    @staticmethod
    def is_doji(open_p, close_p, high, low) -> bool:
        """
        Open and Close are virtually the same. Represents indecision.
        """
        body = abs(close_p - open_p)
        total_range = high - low
        if total_range == 0: return False
        
        return body <= (total_range * 0.1) # Body is less than 10% of range

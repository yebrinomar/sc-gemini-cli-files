from src.core.models import OrderBookEvent

class LOBAnalyzer:
    """
    Expert Microstructure Analysis (Limit Order Book).
    Detects instant imbalance to predict short-term price direction.
    Used in HFT-like strategies.
    """
    
    @staticmethod
    def calculate_imbalance(event: OrderBookEvent, depth: int = 5) -> float:
        """
        Calculates the Volume Imbalance between top Bids and top Asks.
        Result: -1 (pure Sell pressure) to 1 (pure Buy pressure).
        """
        # Take the top 'depth' levels
        bids = event.bids[:depth]
        asks = event.asks[:depth]
        
        total_bid_vol = sum(level[1] for level in bids)
        total_ask_vol = sum(level[1] for level in asks)
        
        if (total_bid_vol + total_ask_vol) == 0:
            return 0.0
            
        return (total_bid_vol - total_ask_vol) / (total_bid_vol + total_ask_vol)

    @staticmethod
    def get_fair_price(event: OrderBookEvent) -> float:
        """
        Calculates the 'Micro-price' or 'Mid-price' weighted by volume.
        More accurate than simple mid-price during fast moves.
        """
        best_bid_p, best_bid_v = event.bids[0]
        best_ask_p, best_ask_v = event.asks[0]
        
        # Weighted Average
        return (best_bid_p * best_ask_v + best_ask_p * best_bid_v) / (best_bid_v + best_ask_v)

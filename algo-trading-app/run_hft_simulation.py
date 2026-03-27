import asyncio
import random
from datetime import datetime
from src.core.models import OrderBookEvent, SignalEvent
from src.core.event_bus import event_bus
from src.strategy.market_making_strategy import market_maker

# Callback to track the Market Maker's quotes
async def track_mm_quotes(event: SignalEvent):
    print(f"  >>> MM QUOTE: {event.side.upper()} at {event.price}")

def generate_mock_order_book(mid_price: float, imbalance: float = 0.0):
    """
    Generates a synthetic LOB with a specific volume imbalance.
    imbalance: -1.0 (all sells) to 1.0 (all buys)
    """
    spread = 2.0
    # Base volume
    base_vol = 10.0
    
    # Apply imbalance to volumes
    bid_vol_mult = 1.0 + imbalance if imbalance > 0 else 1.0 - abs(imbalance) * 0.5
    ask_vol_mult = 1.0 - imbalance if imbalance > 0 else 1.0 + abs(imbalance) * 0.5
    
    bids = [[mid_price - (i + 1), (base_vol - i) * bid_vol_mult] for i in range(5)]
    asks = [[mid_price + (i + 1), (base_vol - i) * ask_vol_mult] for i in range(5)]
    
    return OrderBookEvent(
        symbol="BTC/USD",
        bids=bids,
        asks=asks,
        timestamp=datetime.now()
    )

async def main():
    print("=== Expert HFT Simulation: Market Making & LOB Imbalance ===")
    event_bus.subscribe(SignalEvent, track_mm_quotes)
    
    base_price = 50000.0
    
    # Scenario 1: Balanced Market
    print("\n[SCENARIO 1] Balanced Market (OBI ~ 0.0)")
    lob_balanced = generate_mock_order_book(base_price, imbalance=0.0)
    await event_bus.publish(lob_balanced)
    await asyncio.sleep(0.1)
    
    # Scenario 2: High Buy Pressure (Predicting Price Up)
    print("\n[SCENARIO 2] High Buy Pressure (OBI > 0.5)")
    # Lots of volume on Bids, very little on Asks
    lob_bullish = generate_mock_order_book(base_price, imbalance=0.8)
    await event_bus.publish(lob_bullish)
    await asyncio.sleep(0.1)
    
    # Scenario 3: High Sell Pressure (Predicting Price Down)
    print("\n[SCENARIO 3] High Sell Pressure (OBI < -0.5)")
    lob_bearish = generate_mock_order_book(base_price, imbalance=-0.8)
    await event_bus.publish(lob_bearish)
    await asyncio.sleep(0.1)

    print("\n=== Simulation Finished ===")

if __name__ == "__main__":
    asyncio.run(main())

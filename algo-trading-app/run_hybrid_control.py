import asyncio
import pandas as pd
from datetime import datetime, timedelta
from src.core.models import MarketEvent, OrderBookEvent
from src.core.event_bus import event_bus
from src.execution.orchestrator import orchestrator

async def main():
    print("=== Hybrid Expert System: Auto Regime vs. Manual Override ===")
    
    # 1. Start in AUTO MODE
    print("\n--- PHASE 1: FULL AUTO MODE ---")
    orchestrator.set_auto_mode()
    
    # Simulate a Trending Market
    print("[SIM] Simulating Bullish Trend...")
    for i in range(10):
        event = MarketEvent(
            symbol="BTC/USD",
            price=50000 + (i * 100), # Upward price
            high=50000 + (i * 100) + 10,
            low=50000 + (i * 100) - 10,
            timestamp=datetime.now()
        )
        await orchestrator.on_market_data(event)
        await asyncio.sleep(0.1)

    # 2. Transition to MANUAL OVERRIDE
    print("\n--- PHASE 2: MANUAL OVERRIDE (User takes control) ---")
    print("[USER] 'I want to force HFT mode for the next few minutes...'")
    orchestrator.set_manual_mode("HFT")
    
    # Even if market is still trending, the Orchestrator will now prioritize HFT
    lob_event = OrderBookEvent(
        symbol="BTC/USD",
        bids=[[51000, 1.5], [50999, 2.0]],
        asks=[[51002, 1.8], [51003, 3.0]],
        timestamp=datetime.now()
    )
    # Market data comes in, but we are in manual mode
    event = MarketEvent(symbol="BTC/USD", price=51000, timestamp=datetime.now())
    await orchestrator.on_market_data(event)
    
    # 3. Return to AUTO MODE
    print("\n--- PHASE 3: RETURNING TO AUTO MODE ---")
    orchestrator.set_auto_mode()
    # Now the analyzer will take over again
    await orchestrator.on_market_data(event)

    print("\n=== Hybrid Control Simulation Finished ===")

if __name__ == "__main__":
    asyncio.run(main())

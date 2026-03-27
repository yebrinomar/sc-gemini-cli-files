import asyncio
import uvicorn
from src.api.server import app
from src.data.websocket_client import MockMarketData
from src.core.event_bus import event_bus
from src.execution.orchestrator import orchestrator
from src.data.ai_sentiment_analyzer import ai_sentiment_analyzer
from src.core.database import init_db
from src.core.db_logger import init_db_logger
from src.core.models import (OrderBookEvent, MarketEvent, OrderEvent)
import random
from datetime import datetime

# Global instance for API control and data simulation
market_data_instance = MockMarketData(symbol="BTC/USD")

async def run_trading_engine():
    """Starts the core trading logic components."""
    global market_data_instance
    print("[ENGINE] Starting Trading Core...")
    
    # Init DB and Logger
    await init_db()
    init_db_logger()
    
    # Lazy imports to start engines
    from src.execution.risk_manager import risk_manager
    from src.analysis.metrics import metrics_engine
    
    # 1. Main Market Feed
    asyncio.create_task(market_data_instance.start_feed())
    
    # 2. Level 2 Order Book Simulation
    async def simulate_lob():
        while True:
            mid = market_data_instance.price
            lob = OrderBookEvent(
                symbol="BTC/USD",
                bids=[[round(mid - i * 0.5, 2), random.uniform(0.1, 2.0)] for i in range(1, 15)],
                asks=[[round(mid + i * 0.5, 2), random.uniform(0.1, 2.0)] for i in range(1, 15)],
                timestamp=datetime.now()
            )
            await event_bus.publish(lob)
            await asyncio.sleep(0.5)

    # 3. AI Sentiment Simulation
    async def simulate_sentiment():
        while True:
            await ai_sentiment_analyzer.analyze_latest_news()
            await asyncio.sleep(15)

    # Start specialized tasks
    asyncio.create_task(simulate_lob())
    asyncio.create_task(simulate_sentiment())
    
    print("[ENGINE] All components running.")
    await asyncio.Future() # Keep engine alive

async def run_api_server():
    """Starts the FastAPI server."""
    config = uvicorn.Config(app, host="0.0.0.0", port=8000, log_level="info")
    server = uvicorn.Server(config)
    await server.serve()

async def main():
    # Run both the Engine and the API concurrently
    await asyncio.gather(
        run_trading_engine(),
        run_api_server()
    )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[SYSTEM] Shutting down...")

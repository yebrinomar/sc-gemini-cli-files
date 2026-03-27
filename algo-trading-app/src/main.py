import asyncio
import sys
from pathlib import Path

# Add the project root to sys.path if not already there
sys.path.append(str(Path(__file__).parent.parent))

from src.data.websocket_client import MockMarketData
from src.strategy.sma_crossover import SMACrossover
from src.execution.order_manager import order_manager
from src.core.event_bus import event_bus
from src.core.models import OrderEvent

from src.core.database import init_db
from src.core.db_logger import init_db_logger

async def log_order_events(event: OrderEvent):
    """Callback for logging order updates to console."""
    print(f"Order Update: {event.order_id} is now {event.status}")
from src.strategy.advanced_strategy import AdvancedVolatilityStrategy
from src.strategy.trend_strategy import TrendStrengthStrategy
from src.strategy.stochastic_strategy import StochasticStrategy
from src.data.sentiment_engine import sentiment_engine
from src.execution.risk_manager import risk_manager

async def main(iterations: int = 200):
    print("Starting Advanced Full-Stack Trading Engine (Risk + Sentiment + Multi-Strat)...")
    
    # Initialize DB and logger
    await init_db()
    init_db_logger()
    
    # Initialize components
    market_data = MockMarketData(symbol="BTC/USDT")
    
    # Initialize Strategies
    strat_vol = AdvancedVolatilityStrategy(name="Beta-Vol")
    strat_trend = TrendStrengthStrategy(name="Delta-Trend")
    strat_stoch = StochasticStrategy(name="Gamma-Stoch")
    
    # Subscribe logger to order updates
    event_bus.subscribe(OrderEvent, log_order_events)
    
    # Start tasks
    print(f"Engine initializing for {iterations} iterations...")
    
    # Background tasks: Feed and Sentiment
    feed_task = asyncio.create_task(market_data.start_feed())
    sentiment_task = asyncio.create_task(sentiment_engine.start())
    
    await asyncio.sleep(iterations)
    
    # Clean stop
    feed_task.cancel()
    sentiment_task.cancel()
    print("Engine stopped.")

if __name__ == "__main__":
    try:
        asyncio.run(main(iterations=200))
    except KeyboardInterrupt:
        print("\nExiting application...")

import asyncio
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from src.core.models import SignalEvent, OrderEvent, OrderStatus, Side, MarketEvent
from src.core.event_bus import event_bus
from src.analysis.backtest_engine import BacktestEngine

# 1. Fast Mock Order Manager for Backtesting (No sleeps)
class FastOrderManager:
    def __init__(self):
        event_bus.subscribe(SignalEvent, self.on_signal)

    async def on_signal(self, signal: SignalEvent):
        # Instant fill for backtest
        order_id = f"sim_{int(datetime.now().timestamp() * 1000)}"
        order = OrderEvent(
            order_id=order_id,
            symbol=signal.symbol,
            side=signal.side,
            quantity=1.0, # Default (Sizer will update if connected)
            price=signal.price,
            status=OrderStatus.FILLED,
            timestamp=signal.timestamp
        )
        await event_bus.publish(order)

from src.data.ai_sentiment_analyzer import ai_sentiment_analyzer

# 2. Geometric Brownian Motion (GBM) Data Generator
def generate_sample_data_gbm(periods=200, S0=100, mu=0.05, sigma=0.2, dt=1/252):
    """
    Generates realistic asset prices using Geometric Brownian Motion (GBM).
    S(t) = S(0) * exp((mu - 0.5 * sigma^2) * dt + sigma * sqrt(dt) * W(t))
    """
    timestamps = [datetime.now() - timedelta(minutes=i) for i in range(periods)][::-1]
    
    # Returns (normally distributed)
    returns = np.random.normal((mu - 0.5 * sigma**2) * dt, sigma * np.sqrt(dt), periods)
    
    # Cumulative returns
    price_path = S0 * np.exp(np.cumsum(returns))
    
    df = pd.DataFrame({
        'close': price_path,
        'high': price_path * (1 + abs(np.random.normal(0, 0.005, periods))),
        'low': price_path * (1 - abs(np.random.normal(0, 0.005, periods)))
    }, index=timestamps)
    
    return df

async def main():
    print("=== Expert Algorithmic Trading System: Backtest Mode (GBM + AI) ===")
    
    # Initialize Components
    _ = FastOrderManager()
    
    # Generate Realistic Market Data using GBM
    data = generate_sample_data_gbm(400, S0=50000, mu=0.1, sigma=0.3)
    
    # Initialize Backtest Engine
    engine = BacktestEngine(initial_balance=10000.0, commission=0.001)
    
    # Run the Backtest with occasional AI sentiment updates
    print(f"Starting Backtest on {len(data)} GBM data points...")
    
    # Simulation Loop
    for i, (timestamp, row) in enumerate(data.iterrows()):
        # Periodic AI News Analysis
        if i % 50 == 0:
            await ai_sentiment_analyzer.analyze_latest_news()
            
        event = MarketEvent(
            symbol="BTC/USD",
            price=row['close'],
            high=row['high'],
            low=row['low'],
            timestamp=timestamp
        )
        await engine.orchestrator.on_market_data(event)
    
    print("\n[SUCCESS] GBM + AI Backtest execution finished.")

if __name__ == "__main__":
    asyncio.run(main())

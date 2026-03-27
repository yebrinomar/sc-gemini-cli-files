import pandas as pd
from datetime import datetime
from src.core.models import MarketEvent, OrderEvent, OrderStatus, Side, AccountUpdateEvent
from src.core.event_bus import event_bus
from src.execution.orchestrator import StrategyOrchestrator
from src.analysis.metrics import PerformanceMetrics

class BacktestEngine:
    """
    Expert Simulation Engine.
    "Replays" historical market data through the event system to test strategies.
    """
    def __init__(self, initial_balance: float = 10000.0, commission: float = 0.001):
        self.initial_balance = initial_balance
        self.balance = initial_balance
        self.commission = commission # 0.1% per trade
        self.trades = []
        self.equity_curve = []
        self.current_positions = {}
        
        # We use the real orchestrator but mock the market
        self.orchestrator = StrategyOrchestrator()
        
        # Subscribe to order fills to track results
        event_bus.subscribe(OrderEvent, self.on_order_fill)

    async def on_order_fill(self, event: OrderEvent):
        """
        Mock Broker logic: Record filled orders during backtest.
        """
        if event.status == OrderStatus.FILLED:
            cost = event.price * event.quantity * self.commission
            # Record trade (Entry or Exit)
            self.trades.append({
                'timestamp': event.timestamp,
                'symbol': event.symbol,
                'side': event.side,
                'price': event.price,
                'qty': event.quantity,
                'commission': cost
            })
            # Simple PnL calculation logic would go here for closed pairs
            # To keep it simple for now, we track cost and execution.

    async def run(self, historical_df: pd.DataFrame):
        """
        Plays back the historical data row by row.
        """
        print(f"Starting Backtest on {len(historical_df)} data points...")
        
        # Emit initial account update
        await event_bus.publish(AccountUpdateEvent(
            balance=self.initial_balance,
            equity=self.initial_balance,
            timestamp=historical_df.index[0]
        ))

        for timestamp, row in historical_df.iterrows():
            # Construct Market Event
            event = MarketEvent(
                symbol="BTC/USD", # Generic symbol
                price=row['close'],
                high=row.get('high', row['close']),
                low=row.get('low', row['close']),
                timestamp=timestamp
            )
            
            # 1. Dispatch to Orchestrator (it will trigger strategies)
            await self.orchestrator.on_market_data(event)
            
            # 2. Track Equity Curve (Price movements affect position value)
            # (Logic for unrealized PnL could be added here)
            self.equity_curve.append(self.balance) # Placeholder
            
        print("Backtest Complete.")
        self.report_results()

    def report_results(self):
        """
        Outputs performance summary.
        """
        trades_df = pd.DataFrame(self.trades)
        # Calculate PnL for closed trades (simplified)
        if not trades_df.empty:
            # We would pair Buy/Sell trades here to get realized PnL
            # For this MVP, we show raw execution data
            print("\n" + "="*40)
            print("BACKTEST SUMMARY")
            print("="*40)
            print(f"Total Transactions: {len(trades_df)}")
            print(f"Total Commissions: ${trades_df['commission'].sum():.2f}")
            print("="*40)
            
            # Pass to Metrics
            # summary = PerformanceMetrics.get_summary(trades_df, self.initial_balance)
            # print(summary)

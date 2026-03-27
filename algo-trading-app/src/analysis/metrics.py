import asyncio
from datetime import datetime
from src.core.models import OrderEvent, OrderStatus, Side, PerformanceMetricsEvent
from src.core.event_bus import event_bus

class MetricsEngine:
    """Calculates real-time trading statistics."""
    def __init__(self):
        self.total_trades = 0
        self.wins = 0
        self.total_pnl = 0.0
        self.max_drawdown = 0.0
        self.peak_pnl = 0.0
        self.last_trade_price = {} # symbol -> price
        
        event_bus.subscribe(OrderEvent, self.on_order_update)

    async def on_order_update(self, event: OrderEvent):
        if event.status == OrderStatus.FILLED:
            # Simple PnL logic for simulation
            # We assume alternating buy/sell for simplicity in this prototype
            if event.symbol in self.last_trade_price:
                entry_price = self.last_trade_price[event.symbol]
                if event.side == Side.SELL: # Closing a long
                    pnl = event.price - entry_price
                else: # Closing a short (theoretical)
                    pnl = entry_price - event.price
                
                self.total_pnl += pnl
                self.total_trades += 1
                if pnl > 0: self.wins += 1
                
                # Drawdown calculation
                if self.total_pnl > self.peak_pnl:
                    self.peak_pnl = self.total_pnl
                dd = self.peak_pnl - self.total_pnl
                if dd > self.max_drawdown:
                    self.max_drawdown = dd
                
                # Clear for next round
                del self.last_trade_price[event.symbol]
                await self.broadcast_metrics()
            else:
                # Store entry price
                self.last_trade_price[event.symbol] = event.price

    async def broadcast_metrics(self):
        win_rate = (self.wins / self.total_trades * 100) if self.total_trades > 0 else 0.0
        event = PerformanceMetricsEvent(
            total_trades=self.total_trades,
            win_rate=round(win_rate, 2),
            total_pnl=round(self.total_pnl, 2),
            max_drawdown=round(self.max_drawdown, 2),
            timestamp=datetime.now()
        )
        await event_bus.publish(event)

metrics_engine = MetricsEngine()

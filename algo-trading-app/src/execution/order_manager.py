import asyncio
from datetime import datetime
from typing import Dict
from src.core.models import SignalEvent, OrderEvent, OrderStatus, Side, CircuitBreakerEvent
from src.core.event_bus import event_bus

from src.execution.position_sizer import position_sizer

class OrderManager:
    def __init__(self, risk_limit: float = 100000.0):
        self.risk_limit = risk_limit
        self.active_orders: Dict[str, OrderEvent] = {}
        self.is_paused = False # Flag para el Circuit Breaker
        # Subscriptions
        event_bus.subscribe(SignalEvent, self.on_signal)
        event_bus.subscribe(CircuitBreakerEvent, self.on_circuit_breaker)

    async def on_circuit_breaker(self, event: CircuitBreakerEvent):
        """Toggles trading status based on circuit breaker."""
        self.is_paused = event.is_active
        if self.is_paused:
            print(f"OrderManager: TRADING PAUSED | Reason: {event.reason}")
        else:
            print("OrderManager: Trading Resumed.")

    async def on_signal(self, signal: SignalEvent):
        """Processes signals and handles order placement."""
        if self.is_paused:
            print("OrderManager: Trading is paused by Circuit Breaker.")
            return

        # Check risk limits
        if signal.price > self.risk_limit:
            print(f"Signal rejected: Price {signal.price} exceeds limit {self.risk_limit}")
            return

        # Dynamic quantity calculation based on ATR if provided
        qty = 1.0
        if signal.atr:
            qty = position_sizer.calculate_quantity(signal.price, signal.atr)
        
        # Place order logic
        order_id = f"ord_{int(datetime.now().timestamp() * 1000)}"
        order = OrderEvent(
            order_id=order_id,
            symbol=signal.symbol,
            side=signal.side,
            quantity=qty,
            price=signal.price,
            status=OrderStatus.PENDING,
            timestamp=datetime.now()
        )
        self.active_orders[order_id] = order
        await event_bus.publish(order)
        
        # Simulate execution
        await asyncio.sleep(0.5)
        order.status = OrderStatus.FILLED
        await event_bus.publish(order)
        print(f"Order {order_id} filled: {order.side} {order.symbol} at {order.price}")

order_manager = OrderManager()

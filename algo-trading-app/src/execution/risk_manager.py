import pandas as pd
from datetime import datetime
from typing import Dict
from src.core.models import MarketEvent, OrderEvent, OrderStatus, Side, AccountUpdateEvent, CircuitBreakerEvent
from src.core.event_bus import event_bus
from src.core.indicators import calculate_atr

class RiskManager:
    """
    Handles Dynamic Trailing Stops based on ATR.
    New: Monitors global drawdown (Circuit Breaker).
    """
    def __init__(self, atr_multiplier: float = 2.0, max_drawdown: float = 0.05):
        self.atr_multiplier = atr_multiplier
        self.max_drawdown = max_drawdown # 5% max drawdown
        self.initial_balance = 0.0
        self.active_positions: Dict[str, Dict] = {}
        # Initialize with dtypes to avoid FutureWarning
        self.market_history = pd.DataFrame({
            'high': pd.Series(dtype='float'),
            'low': pd.Series(dtype='float'),
            'price': pd.Series(dtype='float')
        })
        
        # Subscriptions
        event_bus.subscribe(OrderEvent, self.on_order_update)
        event_bus.subscribe(MarketEvent, self.on_market_data)
        event_bus.subscribe(AccountUpdateEvent, self.on_account_update)

    async def on_account_update(self, event: AccountUpdateEvent):
        # Set initial balance if first update
        if self.initial_balance == 0:
            self.initial_balance = event.balance
            return
            
        # Check global drawdown
        current_drawdown = (self.initial_balance - event.equity) / self.initial_balance
        if current_drawdown >= self.max_drawdown:
            msg = f"GLOBAL CIRCUIT BREAKER: Max Drawdown {current_drawdown:.2%} hit. Pausing trading."
            print(f"RiskManager: {msg}")
            await event_bus.publish(CircuitBreakerEvent(
                is_active=True,
                reason=msg,
                timestamp=datetime.now()
            ))

    async def on_order_update(self, event: OrderEvent):
        if event.status == OrderStatus.FILLED:
            # Register a new active position to track
            self.active_positions[event.order_id] = {
                'symbol': event.symbol,
                'side': event.side,
                'entry_price': event.price,
                'high_water_mark': event.price if event.side == Side.BUY else float('inf'),
                'low_water_mark': event.price if event.side == Side.SELL else float('-inf'),
                'current_sl': 0.0
            }
            # print(f"RiskManager: Tracking new {event.side} position for {event.symbol}")

    async def on_market_data(self, event: MarketEvent):
        # Update history for ATR calculation
        new_row = pd.DataFrame({
            'high': [event.high or event.price],
            'low': [event.low or event.price],
            'price': [event.price]
        }, index=[event.timestamp])
        
        if self.market_history.empty:
            self.market_history = new_row
        else:
            self.market_history = pd.concat([self.market_history, new_row])

        if len(self.market_history) > 20:
            df = self.market_history.tail(20)
            atr_series = calculate_atr(df['high'], df['low'], df['price'])
            curr_atr = atr_series.iloc[-1]

            # Check all active positions
            to_remove = []
            for order_id, pos in self.active_positions.items():
                if pos['symbol'] == event.symbol:
                    if pos['side'] == Side.BUY:
                        # Update high water mark
                        if event.price > pos['high_water_mark']:
                            pos['high_water_mark'] = event.price
                        
                        # Calculate trailing SL
                        new_sl = pos['high_water_mark'] - (curr_atr * self.atr_multiplier)
                        pos['current_sl'] = max(pos.get('current_sl', 0), new_sl)

                        # Check exit
                        if event.price <= pos['current_sl']:
                            print(f"RiskManager: [STOP LOSS HIT] Closing BUY {event.symbol} at {event.price} (SL: {pos['current_sl']:.2f})")
                            to_remove.append(order_id)
                    
                    elif pos['side'] == Side.SELL:
                        # Update low water mark
                        if event.price < pos['low_water_mark']:
                            pos['low_water_mark'] = event.price
                        
                        # Calculate trailing SL (higher than price for shorts)
                        new_sl = pos['low_water_mark'] + (curr_atr * self.atr_multiplier)
                        if pos['current_sl'] == 0: pos['current_sl'] = float('inf')
                        pos['current_sl'] = min(pos['current_sl'], new_sl)

                        # Check exit
                        if event.price >= pos['current_sl']:
                            print(f"RiskManager: [STOP LOSS HIT] Closing SELL {event.symbol} at {event.price} (SL: {pos['current_sl']:.2f})")
                            to_remove.append(order_id)

            for oid in to_remove:
                del self.active_positions[oid]

risk_manager = RiskManager()

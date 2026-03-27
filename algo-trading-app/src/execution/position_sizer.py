from typing import Optional
from src.core.models import AccountUpdateEvent, Side
from src.core.event_bus import event_bus

class PositionSizer:
    """
    Calculates the quantity to trade based on account balance, 
    risk percentage, and market volatility (ATR).
    """
    def __init__(self, risk_per_trade: float = 0.01, default_balance: float = 10000.0):
        self.risk_per_trade = risk_per_trade
        self.current_balance = default_balance
        self.current_equity = default_balance
        
        # Subscribe to account updates
        event_bus.subscribe(AccountUpdateEvent, self.on_account_update)

    async def on_account_update(self, event: AccountUpdateEvent):
        self.current_balance = event.balance
        self.current_equity = event.equity

    def calculate_quantity(self, price: float, atr: float, multiplier: float = 2.0) -> float:
        """
        Calculates quantity: (Balance * Risk%) / (ATR * Multiplier)
        The denominator represents the cash risk if the stop loss (ATR-based) is hit.
        """
        if atr <= 0 or price <= 0:
            return 1.0 # Fallback to default
            
        risk_amount = self.current_balance * self.risk_per_trade
        stop_loss_distance = atr * multiplier
        
        if stop_loss_distance == 0:
            return 1.0
            
        quantity = risk_amount / stop_loss_distance
        
        # Avoid zero or negative quantities
        return max(0.001, round(quantity, 4))

position_sizer = PositionSizer()

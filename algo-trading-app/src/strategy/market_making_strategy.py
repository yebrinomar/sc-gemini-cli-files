from src.strategy.base_strategy import BaseStrategy
from src.core.models import MarketEvent

class MarketMakerStrategy(BaseStrategy):
    """Placeholder for HFT / Market Making logic."""
    def __init__(self, name: str):
        super().__init__(name)

    async def on_market_data(self, event: MarketEvent):
        # MM logic usually reacts to OrderBook events, 
        # but we keep it here for orchestrator compatibility.
        pass

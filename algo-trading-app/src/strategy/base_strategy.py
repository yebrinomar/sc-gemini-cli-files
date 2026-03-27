from abc import ABC, abstractmethod
from src.core.models import MarketEvent, SignalEvent
from src.core.event_bus import event_bus

class BaseStrategy(ABC):
    def __init__(self, name: str):
        self.name = name
        # We'll subscribe to market data in the orchestrator or here
        event_bus.subscribe(MarketEvent, self.on_market_data)

    @abstractmethod
    async def on_market_data(self, event: MarketEvent):
        """Processes market data and generates signals."""
        pass

    async def emit_signal(self, signal: SignalEvent):
        """Publishes a signal event."""
        await event_bus.publish(signal)

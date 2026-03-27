import asyncio
from typing import Dict, List, Any
from src.core.models import MarketEvent, SignalEvent, Side, AccountUpdateEvent
from src.core.event_bus import event_bus
from src.analysis.market_regime import MarketRegimeAnalyzer, MarketRegimeType
from src.strategy.base_strategy import BaseStrategy
from src.strategy.adx_trend_strategy import ADXTrendStrategy
from src.strategy.stochastic_strategy import StochasticStrategy # Use as Mean Reversion

from src.strategy.market_making_strategy import MarketMakerStrategy

class StrategyOrchestrator:
    """
    Expert System Manager.
    Supports AUTO (Regime-based) and MANUAL (User-selected) modes.
    """
    def __init__(self):
        self.regime_analyzer = MarketRegimeAnalyzer()
        self.strategies: Dict[str, Any] = {}
        self.active_strategies: List[str] = []
        
        # Operational Modes
        self.mode = "AUTO" # "AUTO" or "MANUAL"
        self.forced_strategy = None
        
        # Initialize Core Strategies
        self.strategies["TREND"] = ADXTrendStrategy("TrendMaster_v1")
        self.strategies["RANGE"] = StochasticStrategy("RangeSniper_v1")
        self.strategies["HFT"] = MarketMakerStrategy("MM-LiquidityProvider")
        
        # Subscribe to market data
        event_bus.subscribe(MarketEvent, self.on_market_data)

    def set_manual_mode(self, strategy_key: str):
        """Forces a specific strategy regardless of market regime."""
        if strategy_key in self.strategies:
            self.mode = "MANUAL"
            self.forced_strategy = strategy_key
            print(f"[ORCHESTRATOR] USER OVERRIDE: Strategy set to {strategy_key}")
        else:
            print(f"[ORCHESTRATOR] Error: Strategy {strategy_key} not found.")

    def set_auto_mode(self):
        """Returns control to the Market Regime Analyzer."""
        self.mode = "AUTO"
        self.forced_strategy = None
        print("[ORCHESTRATOR] MODE: AUTO (Regime analysis enabled)")

    async def on_market_data(self, event: MarketEvent):
        # 1. Update Market Context
        current_regime = self.regime_analyzer.update(event)
        
        # 2. Strategy Selection Logic
        # ------------------------------------------------
        if self.mode == "MANUAL" and self.forced_strategy:
            active = [self.forced_strategy]
            # Manual execution (Note: HFT handles its own events, but we track it here)
            if self.forced_strategy != "HFT":
                await self.strategies[self.forced_strategy].on_market_data(event)
        else:
            # AUTO MODE Logic
            active = []
            if current_regime in [MarketRegimeType.TRENDING_BULL, MarketRegimeType.TRENDING_BEAR]:
                print(f"[ORCHESTRATOR] Regime: {current_regime.value} -> Activating TREND")
                active.append("TREND")
                await self.strategies["TREND"].on_market_data(event)
                
            elif current_regime == MarketRegimeType.RANGING_LOW_VOL:
                # Expert choice: In low vol, we can do HFT (Market Making) OR Range Reversion
                print(f"[ORCHESTRATOR] Regime: {current_regime.value} -> Activating HFT (Market Maker)")
                active.append("HFT")
                # HFT Strategy reacts to OrderBookEvents directly, 
                # but we could also feed it market events here if needed.
                
            elif current_regime == MarketRegimeType.RANGING_HIGH_VOL:
                print(f"[ORCHESTRATOR] Regime: {current_regime.value} -> CAUTION (Range strategy active)")
                active.append("RANGE")
                await self.strategies["RANGE"].on_market_data(event)

        self.active_strategies = active

orchestrator = StrategyOrchestrator()

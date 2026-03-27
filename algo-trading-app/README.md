# Gemini CLI Context: Algo Trading App

This project is a professional-grade algorithmic trading prototype built with Python, featuring an event-driven architecture and a  
focus on modularity, risk management, institutional-grade backtesting, and a real-time interactive dashboard.

## Project Overview

The **Algo Trading App** is designed to handle the full lifecycle of an automated trading system, from market data ingestion and  
sentiment analysis to strategy execution and performance tracking. It supports multi-symbol trading, dynamic regime detection,  
user-controlled modes (AUTO/MANUAL), and paper trading simulation.

### Architecture & Key Components

- **Core (`src/core/`)**:
  - `event_bus.py`: Decoupled communication using an asynchronous `EventBus`.
  - `models.py`: Type-safe data structures using Pydantic (MarketEvent, SignalEvent, OrderEvent, etc.).
  - `database.py` & `db_logger.py`: Persistent storage of orders and status updates using SQLAlchemy and SQLite.
  - `indicators.py`: Implementation of technical indicators (RSI, MACD, Bollinger Bands, ATR, ADX, etc.).
- **Strategy (`src/strategy/`)**:
  - `base_strategy.py`: Abstract base class for all trading logic.
  - `adx_trend_strategy.py`: Advanced trend-following strategy using ADX and EMA crossovers.
  - `stochastic_strategy.py`: Mean reversion strategy with sentiment filtering.
  - `market_making_strategy.py`: Expert strategy for providing liquidity and capturing spread, with dynamic spread adjustment.
  - `sentiment_strategy.py`: New strategy reacting to AI sentiment analysis.
- **Execution (`src/execution/`)**:
  - `order_manager.py`: Handles order placement, uses configured `exchange_client` for real/mock orders.
  - `risk_manager.py`: Manages trailing stops (ATR-based) and a global **Circuit Breaker** (Drawdown protection).
  - `position_sizer.py`: Dynamically calculates trade quantities based on account balance and market volatility.
  - `orchestrator.py`: An expert system that activates/deactivates strategies based on market regime and user mode (AUTO/MANUAL) across multiple symbols.
- **Analysis (`src/analysis/`)**:
  - `backtest_engine.py`: Simulates historical trading, supports multiple symbols, uses configured `exchange_client`, and provides per-symbol and consolidated performance metrics.
  - `market_regime.py`: Classifies market states (Trending, Ranging, Breakout) to inform the orchestrator.
  - `patterns.py`: Recognizes Japanese candlestick patterns.
  - `metrics.py`: Calculates professional performance metrics like Sharpe Ratio and Maximum Drawdown.
- **Data (`src/data/`)**:
  - `exchange_clients/` (base, mock, ccxt): Abstract base, mock client, and `ccxt` client for exchange interactions.
  - `ai_sentiment_analyzer.py`: Simulates news sentiment analysis using AI.
- **API (`src/api/`)**:
  - `server.py`: FastAPI backend with WebSockets for real-time data broadcast, UI command handling, portfolio data endpoints, and orchestrator state broadcasting.
- **Frontend (`frontend/`)**:
  - `index.html`: Professional dashboard UI with real-time data, multi-symbol selection, strategy controls, portfolio overview, and charting.

## Technologies

- **Runtime**: Python 3.12 (managed by `.python-version`)
- **Dependency Management**: `uv`
- **Data Processing**: `pandas`, `numpy`
- **Persistence**: `SQLAlchemy`, `aiosqlite`
- **Modeling**: `pydantic`
- **Concurrency**: `asyncio`
- **Backend API**: `FastAPI` with WebSockets.
- **Frontend**: Static HTML/JavaScript with Tailwind CSS & Lucide Icons for dashboard UI.

## Getting Started & Running the Application

### 1. Setup Environment

Ensure you have `uv` installed. Then, synchronize the project's dependencies:
uv sync

### 2. Configuration

Create a `.env` file in the root directory to specify your trading environment and API credentials:
--- Exchange Configuration ---
Set to your desired exchange (e.g., binance, bybit, kraken) or 'mock' for simulation
EXCHANGE_ID=mock

Comma-separated list of trading pairs to monitor/trade
SYMBOLS=BTC/USDT,ETH/USDT

--- API Credentials (for real exchanges) ---
Leave empty for mock or if not using authenticated features
EXCHANGE_API_KEY=YOUR_API_KEY
EXCHANGE_API_SECRET=YOUR_API_SECRET

--- Mock Exchange Configuration (used if EXCHANGE_ID=mock) ---
INITIAL_PRICE=50000.0
VOLATILITY=0.005
REFRESH_RATE=0.5

### 3. Run the Application (Backend + API Server)

This command starts the trading engine, the FastAPI backend, and the WebSocket server concurrently.
uv run python main_with_api.py

The API server will be accessible at `http://localhost:8000`.

### 4. Access the Dashboard (Frontend)

Once the backend is running, open the `frontend/index.html` file in your web browser. It will automatically connect to the WebSocket  
API (`ws://localhost:8000/ws`) to display real-time data and allow control.

### 5. Verify Persistence (Optional)

Check the SQLite database for order logs:
uv run python check_db.py

## Development Conventions

1.  **Event-Themed Communication**: Components communicate via `event_bus.publish()` and `event_bus.subscribe()`. Avoid direct calls
    between unrelated components.
2.  **Async-First**: The application leverages `asyncio` extensively. All I/O and long-running tasks should be `await`ed.
3.  **Modularity**: Strategies inherit from `BaseStrategy`. Exchange clients abstract external interactions.
4.  **Configuration-Driven**: Use `.env` for environment-specific settings (exchange, symbols, keys).
5.  **Type Safety**: Pydantic models ensure data consistency.
6.  **Risk Management**: Utilize `PositionSizer`, `RiskManager`, and `CircuitBreakerEvent` for robust trading.
7.  **Multi-Symbol Support**: The system is designed to handle multiple trading pairs, configured via `SYMBOLS` in `.env` and managed
    by `StrategyOrchestrator`.

## Next Steps for Enhancement

We have established a robust, multi-symbol, and configurable trading system with a professional, interactive dashboard. The next  
areas for enhancement include:

1.  **Live Trading with `ccxt`**: Fully enable real-time order placement and data streams using `CCXTExchangeClient`.
2.  **Further Dashboard UI/UX Refinements**: Enhance charting interactivity, add more detailed portfolio views per symbol, and refine
    visual alerts for market events and strategy signals.
3.  **Strategy Optimizations**: Develop more complex strategies (e.g., sentiment-driven, arbitrage) or refine existing ones (e.g.,  
    dynamic spreads for Market Maker).
4.  **Rigorous Testing**: Conduct extensive backtesting with real historical data and simulated live trading (paper trading) to  
    validate performance and resilience.

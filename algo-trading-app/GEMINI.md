# GEMINI.md - Instructional Context for Algo Trading App

## Project Overview
This project is a professional-grade algorithmic trading prototype built with Python, featuring an event-driven architecture. It supports multi-symbol trading, market regime analysis, AI-driven sentiment analysis, and backtesting. The system is designed to handle market data, signal generation, order management, and portfolio tracking with a high degree of modularity and extensibility.

### Key Components
- **Core (`src/core/`)**: Event bus (`event_bus.py`), data models (`models.py`), database persistence (`database.py`, `db_logger.py`), and technical indicators (`indicators.py`).
- **Strategy (`src/strategy/`)**: A suite of strategies including `ADXTrendStrategy`, `StochasticStrategy`, `MarketMakerStrategy`, and `SentimentStrategy`.
- **Execution (`src/execution/`)**: Components for order management, risk control, position sizing, and a strategy orchestrator.
- **Analysis (`src/analysis/`)**: Tools for backtesting (`backtest_engine.py`), market regime classification, candlestick pattern recognition, and performance metrics.
- **Exchange Clients (`src/exchange/`)**: Abstraction layer (`BaseExchangeClient`) supporting mock simulations and real exchange connectivity via `ccxt`.
- **API & UI (`src/api/`, `frontend/`)**: FastAPI backend with WebSocket support for real-time broadcasting and a modern, interactive dashboard using Tailwind CSS and Lightweight Charts.

## Building and Running
The project is managed using `uv`.

1. **Environment Setup**:
   ```bash
   uv sync
   ```

2. **Run Trading Engine & API Server**:
   ```bash
   uv run python main_with_api.py
   ```

3. **Run Backtests**:
   ```bash
   uv run python run_backtest.py
   ```

4. **Database Verification**:
   ```bash
   uv run python check_db.py
   ```

## Development Conventions
- **Event-Driven**: All inter-component communication happens via the `event_bus`. Direct calls are discouraged.
- **Async/Await**: The application is fully asynchronous, utilizing `asyncio`.
- **Modular Design**: Strategies must inherit from `BaseStrategy`. Exchange interactions are encapsulated in clients following the `BaseExchangeClient` interface.
- **Configuration**: System parameters (exchanges, symbols, API keys) are managed in the `.env` file.
- **Type Safety**: Pydantic models are used for all event structures to ensure data validation and consistency.
- **Dashboard UI**: The frontend is a static web application (`frontend/index.html`) communicating via WebSockets. It uses Tailwind CSS for styling and `Lightweight Charts` for visualization.

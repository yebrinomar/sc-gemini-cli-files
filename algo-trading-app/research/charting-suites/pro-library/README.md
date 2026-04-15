# Level Pro: TradingView Advanced Charts (Charting Library)

The **Advanced Charts** library is the professional-grade tool used by most major exchanges (Binance, Bybit, etc.). It is identical to the one on `tradingview.com/chart`.

## Key Features
- **Pine Script Support:** Native execution of custom technical indicators.
- **70+ Drawing Tools:** Full suite including Trendlines, Fibonacci, and Gann tools.
- **100+ Indicators:** Professional technical analysis indicators built-in.
- **Customization:** Extremely deep widget overrides for UI consistency.

## Implementation Guide
1. **Access:** You must apply for a license [here](https://www.tradingview.com/HTML5-stock-forex-bitcoin-charting-library/). It is free for public websites but requires technical vetting.
2. **Data Model:** Uses a "Pull" model. You must implement a `Datafeed` bridge (JS Object with specific methods like `getBars`, `subscribeBars`).
3. **Setup Example:**
   ```javascript
   const widget = new TradingView.widget({
     symbol: 'BTCUSD',
     interval: 'D',
     container: 'tv_chart_container',
     library_path: '/static/charting_library/',
     datafeed: new MyDatafeedAPI(),
     locale: 'en',
     disabled_features: ["use_localstorage_for_settings"],
     enabled_features: ["study_templates"],
     charts_storage_url: 'https://saveload.tradingview.com',
     client_id: 'tradingview.com',
     user_id: 'public_user_id',
     fullscreen: false,
     autosize: true,
   });
   ```

## Performance
- Optimized for desktop and complex analysis.
- Larger bundle size (~1.5MB) compared to Lightweight charts.

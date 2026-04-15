# Level Mid: TradingView Technical Analysis Widget

The **Technical Analysis Widget** is a "plug-and-play" iframe-based solution. It is extremely easy to embed but provides less control over your internal data.

## Key Features
- **Zero Coding:** Most configuration is done via a visual builder.
- **Real-time Data:** Uses TradingView's proprietary data feeds (requires no backend work for standard symbols).
- **Responsive:** Adjusts to any container size automatically.

## Implementation Example
```html
<!-- TradingView Widget BEGIN -->
<div class="tradingview-widget-container">
  <div id="tradingview_54321"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
  <script type="text/javascript">
  new TradingView.widget({
    "width": 980,
    "height": 610,
    "symbol": "NASDAQ:AAPL",
    "interval": "D",
    "timezone": "Etc/UTC",
    "theme": "dark",
    "style": "1",
    "locale": "en",
    "toolbar_bg": "#f1f3f6",
    "enable_publishing": false,
    "allow_symbol_change": true,
    "container_id": "tradingview_54321"
  });
  </script>
</div>
<!-- TradingView Widget END -->
```

## When to use
- You need a professional chart **quickly**.
- You don't need to display custom data from your own trading engine/database.

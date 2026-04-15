# Level Open Source: KLineCharts vs ApexCharts

These libraries are the best middle ground between performance and features without licensing hurdles.

## 1. KLineCharts (Recommended for Trading UIs)
Used by many crypto and fintech startups. It's specifically built for financial charts and has a TradingView-like look.

### Features
- **Drawing Tools:** Native support for lines, shapes, and annotations.
- **Custom Indicators:** Easy to extend with new technical analysis.
- **Highly Performant:** Uses Canvas/SVG for smooth updates.
- **Multi-pane:** Support for multiple technical indicator panes.

### Implementation Snippet
```javascript
import { init } from 'klinecharts';
const chart = init('chart-container');
chart.applyOptions({
  grid: { show: true, horizontal: { show: true, size: 1, color: '#333' } }
});
chart.applyNewData(myData);
```

## 2. ApexCharts
A general-purpose SVG charting library. Very visually appealing but less optimized for high-frequency trading data than KLineCharts.

### Features
- **Modern UI:** Beautiful gradients and animations by default.
- **Responsive:** Excellent out-of-the-box responsiveness.
- **React/Vue Support:** Native wrappers for all major frameworks.

## Comparison Summary
| Library | Best for... | Performance | Drawing Tools |
| :--- | :--- | :--- | :--- |
| **KLineCharts** | Professional Trading UIs | High | Excellent |
| **ApexCharts** | Analytical Dashboards | Medium | Basic |

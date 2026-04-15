import { useEffect, useRef } from 'react';
import { init, Chart, KLineData, OverlayCreate, dispose, registerOverlay } from 'klinecharts';

// Register a robust Price Range Tool with Auto-Positioning Percentage
registerOverlay({
  name: 'priceRange',
  totalStep: 3,
  needDefaultRule: false,
  render: (args) => {
    const { points } = args;
    if (points.length < 2) return [];
    
    const p1 = points[0];
    const p2 = points[1];
    const diff = p2.value - p1.value;
    const percent = ((diff / p1.value) * 100).toFixed(2);
    
    const isUp = diff >= 0;
    const color = isUp ? '#10b981' : '#ef4444';
    const bgColor = isUp ? 'rgba(16, 185, 129, 0.2)' : 'rgba(239, 68, 68, 0.2)';

    return [
      {
        type: 'rect',
        attrs: {
          x: Math.min(p1.x, p2.x),
          y: Math.min(p1.y, p2.y),
          width: Math.abs(p2.x - p1.x),
          height: Math.abs(p2.y - p1.y)
        },
        styles: { style: 'fill', color: bgColor }
      },
      {
        type: 'line',
        attrs: { x1: p1.x, y1: p1.y, x2: p2.x, y2: p2.y },
        styles: { color: color, size: 2, style: 'dash' }
      },
      {
        type: 'text',
        attrs: {
          x: p2.x + 15,
          y: p2.y,
          text: `${isUp ? '▲' : '▼'} ${percent}% (${diff.toFixed(1)})`
        },
        styles: { 
          color: '#fff', 
          backgroundColor: isUp ? '#059669' : '#b91c1c', 
          paddingLeft: 8, paddingRight: 8, paddingTop: 4, paddingBottom: 4,
          borderRadius: 4, weight: 'bold', size: 12
        }
      }
    ];
  }
});

interface TradingChartProps {
  data: KLineData[];
  overlays?: OverlayCreate[];
  indicators?: string[];
  config?: any;
  isMagnetActive?: boolean;
  onChartInit?: (chart: Chart) => void;
}

const TradingChart = ({ data, overlays = [], indicators = [], config, isMagnetActive, onChartInit }: TradingChartProps) => {
  const chartRef = useRef<HTMLDivElement>(null);
  const chartInstance = useRef<Chart | null>(null);
  const prevIndicators = useRef<string[]>([]);

  useEffect(() => {
    if (chartRef.current) {
      chartInstance.current = init(chartRef.current, {
        grid: { show: true, horizontal: { color: '#1a1a1a' }, vertical: { color: '#1a1a1a' } },
        candle: { type: 'candle_solid', priceLine: { show: true, color: '#10b981' } }
      });

      if (onChartInit) onChartInit(chartInstance.current);
      const ro = new ResizeObserver(() => chartInstance.current?.resize());
      ro.observe(chartRef.current);
      
      return () => { ro.disconnect(); if (chartRef.current) dispose(chartRef.current); };
    }
  }, []);

  // 1. Live Config & Magnet
  useEffect(() => {
    if (chartInstance.current && config) {
      chartInstance.current.setStyles({
        grid: { show: config.showGrid },
        xAxis: { show: config.showScales },
        yAxis: { show: config.showScales, type: config.isLogarithmic ? 'log' : 'normal' },
        candle: { type: config.chartType, showPriceLine: config.showPriceLine },
        overlay: { point: { radius: isMagnetActive ? 6 : 0 } }
      });
    }
  }, [config, isMagnetActive]);

  // 2. Continuous Data Update
  useEffect(() => {
    if (chartInstance.current && data.length > 0) {
      chartInstance.current.applyNewData(data);
    }
  }, [data]);

  // 3. INDICATORS MANAGEMENT (Pane-safe logic)
  useEffect(() => {
    const chart = chartInstance.current;
    if (!chart) return;

    const mainInds = ['MA', 'BOLL'];
    const subInds = ['MACD', 'RSI', 'KDJ'];

    // Update main pane
    mainInds.forEach(id => {
      chart.removeIndicator('candle_pane', id);
      if (indicators.includes(id)) chart.createIndicator(id, true, { id: 'candle_pane' });
    });

    // Update sub panes
    subInds.forEach(id => {
      const paneId = `pane_${id}`;
      chart.removeIndicator(paneId);
      if (indicators.includes(id)) {
        chart.createIndicator(id, false, { id: paneId });
        if (id === 'RSI') {
          chart.createOverlay({ name: 'horizontalLine', points: [{ value: 30 }], styles: { line: { color: 'rgba(239, 68, 68, 0.4)', style: 'dash' } } }, paneId);
          chart.createOverlay({ name: 'horizontalLine', points: [{ value: 70 }], styles: { line: { color: 'rgba(239, 68, 68, 0.4)', style: 'dash' } } }, paneId);
        }
      }
    });

    // Execution Overlays
    overlays.forEach((o, i) => chart.createOverlay({ ...o, id: `sys_${i}` }));

  }, [indicators, overlays]);

  return <div ref={chartRef} className="w-full h-full min-h-[300px]" />;
};

export default TradingChart;

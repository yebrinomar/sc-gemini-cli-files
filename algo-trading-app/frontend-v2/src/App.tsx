import React, { useState, useEffect, useRef, useMemo } from 'react';
import Header from './components/ui/Header';
import Sidebar from './components/ui/Sidebar';
import Toolbar from './components/ui/Toolbar';
import TradingChart from './components/TradingChart';
import { useTradingSocket } from './hooks/useTradingSocket';
import { KLineData, Chart } from 'klinecharts';

const App: React.FC = () => {
  const { marketData, metrics, orderBook, messages } = useTradingSocket('ws://localhost:8000/ws');
  
  const rawTicks = useRef<{timestamp: number, price: number}[]>([]);
  const chartInstance = useRef<Chart | null>(null);
  const [chartData, setChartData] = useState<KLineData[]>([]);
  const [timeframe, setTimeframe] = useState(1);
  const [showSettings, setShowSettings] = useState(false);
  const [showIndicatorMenu, setShowIndicatorMenu] = useState(false);
  const [activeIndicators, setActiveIndicators] = useState<string[]>(['MA']);
  const [activeDrawing, setActiveDrawing] = useState<string | null>(null);
  const [isMagnetActive, setIsMagnetActive] = useState(true);

  const [chartConfig, setChartConfig] = useState({
    showGrid: true, showScales: true, showLabels: true,
    chartType: 'candle_solid', showPriceLine: true, isLogarithmic: false
  });

  const timeframes = [
    { label: '1S', value: 1 }, { label: '5S', value: 5 }, { label: '1M', value: 60 }, { label: '1H', value: 3600 }
  ];

  const indicatorsList = [
    { id: 'MA', label: 'Moving Average' }, { id: 'BOLL', label: 'Bollinger Bands' },
    { id: 'MACD', label: 'MACD' }, { id: 'RSI', label: 'RSI' }, { id: 'KDJ', label: 'Stochastic' }
  ];

  useEffect(() => {
    const now = Date.now();
    const seed = [];
    let p = 50000;
    for (let i = 1000; i > 0; i--) { p += (Math.random()-0.5)*10; seed.push({ timestamp: now - i*1000, price: p }); }
    rawTicks.current = seed;
    reSampleData(1);
  }, []);

  useEffect(() => {
    if (marketData) {
      const t = Date.now();
      rawTicks.current = [...rawTicks.current, { timestamp: t, price: marketData.price }].slice(-10000);
      const d = timeframe * 1000;
      const bucket = Math.floor(t / d) * d;
      setChartData(prev => {
        const last = prev[prev.length - 1];
        if (!last || bucket > last.timestamp) {
          return [...prev, { timestamp: bucket, open: last ? last.close : marketData.price, high: marketData.price, low: marketData.price, close: marketData.price, volume: 0 }].slice(-1000);
        }
        return [...prev.slice(0, -1), { ...last, high: Math.max(last.high, marketData.price), low: Math.min(last.low, marketData.price), close: marketData.price }];
      });
    }
  }, [marketData, timeframe]);

  const reSampleData = (s: number) => {
    const d = s * 1000;
    const candles: Map<number, KLineData> = new Map();
    rawTicks.current.forEach(t => {
      const b = Math.floor(t.timestamp / d) * d;
      if (!candles.has(b)) candles.set(b, { timestamp: b, open: t.price, high: t.price, low: t.price, close: t.price, volume: 0 });
      else { const c = candles.get(b)!; c.high = Math.max(c.high, t.price); c.low = Math.min(c.low, t.price); c.close = t.price; }
    });
    setChartData(Array.from(candles.values()).sort((a,b) => a.timestamp - b.timestamp));
  };

  const executionOverlays = useMemo(() => {
    return messages.map((m, i) => ({
      name: m.side === 'buy' ? 'arrowUp' : 'arrowDown',
      points: [{ timestamp: m.timestamp, value: m.price }],
      styles: { line: { color: m.side === 'buy' ? '#10b981' : '#ef4444' } },
      extendData: m.side.toUpperCase()
    }));
  }, [messages]);

  return (
    <div className="h-screen flex flex-col bg-[#050505] text-gray-300 font-sans select-none overflow-hidden">
      <Header totalPnl={metrics?.total_pnl || 0} currentPrice={marketData?.price || 0} />
      
      <main className="flex-1 flex overflow-hidden min-h-0">
        <Sidebar 
          activeDrawing={activeDrawing} 
          onSelectDrawing={(id) => { setActiveDrawing(id); chartInstance.current?.createOverlay({ name: id }); }}
          onClear={() => chartInstance.current?.removeOverlay()}
          isMagnetActive={isMagnetActive}
          onToggleMagnet={() => setIsMagnetActive(!isMagnetActive)}
        />

        <section className="flex-1 flex flex-col relative bg-[#050505] min-w-0">
          <Toolbar 
            timeframes={timeframes} currentTimeframe={timeframe} 
            onTimeframeChange={(v) => { setTimeframe(v); reSampleData(v); }}
            indicators={indicatorsList} activeIndicators={activeIndicators}
            onToggleIndicator={(id) => setActiveIndicators(prev => prev.includes(id) ? prev.filter(i => i !== id) : [...prev, id])}
            showIndicatorMenu={showIndicatorMenu} setShowIndicatorMenu={setShowIndicatorMenu}
            showSettings={showSettings} setShowSettings={setShowSettings}
            chartConfig={chartConfig}
            onToggleConfig={(k) => setChartConfig(prev => ({ ...prev, [k]: !prev[k as keyof typeof chartConfig] }))}
            onSetChartType={(t) => setChartConfig(prev => ({ ...prev, chartType: t }))}
            lastCandle={chartData[chartData.length - 1] || { open: 0, high: 0, low: 0, close: 0 }}
          />

          {/* This wrapper ensures the chart fills available height and redimension indicators internally */}
          <div className="flex-1 min-h-0 relative">
            <TradingChart 
              data={chartData} overlays={executionOverlays} 
              indicators={activeIndicators} config={chartConfig} 
              isMagnetActive={isMagnetActive}
              onChartInit={(c) => chartInstance.current = c} 
            />
          </div>
        </section>

        <aside className="w-60 border-l border-white/5 bg-[#080808] flex flex-col shrink-0 overflow-hidden">
          <div className="p-4 border-b border-white/5 bg-white/[0.02] text-center font-black text-[9px] text-white/30 uppercase tracking-widest">Order Depth</div>
          <div className="flex-1 p-3 font-mono text-[9px] flex flex-col overflow-hidden">
            <div className="flex-1 flex flex-col-reverse text-rose-500/60 overflow-hidden">
              {orderBook?.asks?.slice(0, 12).map((a: any, i: number) => (
                <div key={i} className="flex justify-between py-0.5 px-2"><span>{a[0].toFixed(1)}</span><span>{a[1].toFixed(2)}</span></div>
              ))}
            </div>
            <div className="py-4 text-center border-y border-white/5 my-2 font-bold text-emerald-400 text-sm">${marketData?.price?.toFixed(1) || '---'}</div>
            <div className="flex-1 text-emerald-500/70 overflow-hidden">
              {orderBook?.bids?.slice(0, 12).map((b: any, i: number) => (
                <div key={i} className="flex justify-between py-0.5 px-2"><span>{b[0].toFixed(1)}</span><span>{b[1].toFixed(2)}</span></div>
              ))}
            </div>
          </div>
        </aside>
      </main>
    </div>
  );
};

export default App;

import React from 'react';
import { ChevronDown, Check, Settings } from 'lucide-react';

interface ToolbarProps {
  timeframes: { label: string, value: number }[];
  currentTimeframe: number;
  onTimeframeChange: (value: number) => void;
  indicators: { id: string, label: string }[];
  activeIndicators: string[];
  onToggleIndicator: (id: string) => void;
  showIndicatorMenu: boolean;
  setShowIndicatorMenu: (show: boolean) => void;
  showSettings: boolean;
  setShowSettings: (show: boolean) => void;
  chartConfig: any;
  onToggleConfig: (key: string) => void;
  onSetChartType: (type: string) => void;
  lastCandle: any;
}

const Toolbar: React.FC<ToolbarProps> = ({
  timeframes, currentTimeframe, onTimeframeChange,
  indicators, activeIndicators, onToggleIndicator,
  showIndicatorMenu, setShowIndicatorMenu,
  showSettings, setShowSettings,
  chartConfig, onToggleConfig, onSetChartType,
  lastCandle
}) => (
  <div className="h-12 border-b border-white/5 flex items-center px-4 justify-between bg-[#0a0a0a] z-40">
    <div className="flex items-center gap-4">
      <div className="flex bg-white/5 rounded-lg p-1 gap-1">
        {timeframes.map(tf => (
          <button 
            key={tf.label} 
            onClick={() => onTimeframeChange(tf.value)} 
            className={`px-2.5 py-1 rounded text-[9px] font-black transition-all ${currentTimeframe === tf.value ? 'bg-emerald-500 text-black shadow-lg' : 'text-white/30 hover:bg-white/10'}`}
          >
            {tf.label}
          </button>
        ))}
      </div>
      
      <div className="relative">
        <button 
          onClick={() => { setShowIndicatorMenu(!showIndicatorMenu); setShowSettings(false); }}
          className={`flex items-center gap-2 px-4 py-1.5 rounded-lg border text-[10px] font-black transition-all ${showIndicatorMenu ? 'bg-white/10 text-white' : 'border-white/5 text-white/40'}`}
        >
          INDICATORS <ChevronDown size={12} />
        </button>
        {showIndicatorMenu && (
          <div className="absolute top-full left-0 mt-2 w-64 bg-[#0f0f0f] border border-white/10 rounded-xl shadow-2xl z-[100] p-2">
            {indicators.map(ind => (
              <button key={ind.id} onClick={() => onToggleIndicator(ind.id)} className="w-full flex items-center justify-between px-3 py-2.5 hover:bg-white/5 rounded-lg group">
                <span className={`text-[10px] font-bold ${activeIndicators.includes(ind.id) ? 'text-emerald-400' : 'text-white/60'}`}>{ind.label}</span>
                {activeIndicators.includes(ind.id) && <Check size={14} className="text-emerald-500" />}
              </button>
            ))}
          </div>
        )}
      </div>

      <div className="flex gap-3 font-mono text-[9px] ml-2 hidden md:flex">
        {['O','H','L','C'].map((l,i) => (
          <div key={l} className="flex gap-1">
            <span className="text-white/10">{l}</span>
            <span className={i===1?'text-emerald-400':i===2?'text-rose-400':'text-white/60'}>
              {[lastCandle.open, lastCandle.high, lastCandle.low, lastCandle.close][i].toFixed(1)}
            </span>
          </div>
        ))}
      </div>
    </div>

    <div className="relative">
      <button onClick={() => { setShowSettings(!showSettings); setShowIndicatorMenu(false); }} className={`p-2 rounded-lg border transition-all ${showSettings ? 'bg-white/10 text-white' : 'text-white/20 border-white/5'}`}>
        <Settings size={16} />
      </button>
      {showSettings && (
        <div className="absolute top-full right-0 mt-2 w-56 bg-[#0f0f0f] border border-white/10 rounded-xl shadow-2xl z-[100] p-3 flex flex-col gap-4">
          <div>
            <div className="text-[8px] font-black text-white/20 uppercase tracking-widest mb-2 px-1">Chart Style</div>
            <div className="grid grid-cols-2 gap-1">
              {['candle_solid', 'candle_stroke', 'ohlc', 'area'].map(type => (
                <button 
                  key={type} 
                  onClick={() => onSetChartType(type)}
                  className={`px-2 py-1.5 rounded text-[9px] font-bold border transition-all ${chartConfig.chartType === type ? 'bg-emerald-500/10 border-emerald-500 text-emerald-400' : 'bg-white/5 border-white/5 text-white/20'}`}
                >
                  {type.split('_')[1] || type}
                </button>
              ))}
            </div>
          </div>
          <div className="space-y-1">
            <div className="text-[8px] font-black text-white/20 uppercase tracking-widest mb-2 px-1 border-t border-white/5 pt-3">Elements</div>
            {['showGrid', 'showPriceLine', 'showScales', 'isLogarithmic'].map(id => (
              <button key={id} onClick={() => onToggleConfig(id)} className="w-full flex items-center justify-between px-2 py-1.5 hover:bg-white/5 rounded-lg">
                <span className={`text-[10px] font-bold ${chartConfig[id] ? 'text-white' : 'text-white/20'}`}>{id.replace('show', '')}</span>
                <div className={`w-6 h-3 rounded-full relative ${chartConfig[id] ? 'bg-emerald-500' : 'bg-white/10'}`}>
                  <div className={`absolute top-0.5 w-2 h-2 bg-white rounded-full transition-all ${chartConfig[id] ? 'left-3.5' : 'left-0.5'}`}></div>
                </div>
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  </div>
);

export default Toolbar;

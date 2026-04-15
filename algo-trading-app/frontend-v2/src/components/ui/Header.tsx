import React from 'react';
import { BarChart4 } from 'lucide-react';

interface HeaderProps {
  totalPnl: number;
  currentPrice: number;
}

const Header: React.FC<HeaderProps> = ({ totalPnl, currentPrice }) => (
  <header className="h-14 border-b border-white/5 flex items-center justify-between px-6 bg-[#0a0a0a] z-[100]">
    <div className="flex items-center gap-6">
      <div className="flex items-center gap-3">
        <div className="w-8 h-8 bg-emerald-500 rounded-lg flex items-center justify-center shadow-lg shadow-emerald-500/20">
          <BarChart4 size={18} className="text-black" />
        </div>
        <h1 className="text-lg font-black tracking-tighter uppercase italic text-white">Institutional <span className="text-emerald-500">v4.1</span></h1>
      </div>
      <div className="h-6 w-[1px] bg-white/10 mx-2"></div>
      <div className="flex flex-col">
        <span className="text-[7px] text-white/20 uppercase font-black tracking-widest">PnL Real-Time</span>
        <span className={`text-sm font-mono font-bold ${totalPnl >= 0 ? 'text-emerald-400' : 'text-rose-400'}`}>
          ${totalPnl?.toLocaleString() || '0.00'}
        </span>
      </div>
    </div>
    <div className="flex items-center gap-4">
      <div className="bg-emerald-500/10 border border-emerald-500/20 px-4 py-1.5 rounded-full flex items-center gap-2">
        <div className="w-1.5 h-1.5 bg-emerald-500 rounded-full animate-pulse"></div>
        <span className="text-[10px] font-black text-emerald-500 uppercase tracking-widest tabular-nums font-mono">
          {currentPrice ? currentPrice.toFixed(2) : '---'}
        </span>
      </div>
    </div>
  </header>
);

export default Header;

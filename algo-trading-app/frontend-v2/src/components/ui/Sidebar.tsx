import React from 'react';
import { Pencil, Trash2, Layers, MousePointer2, Ruler, Magnet } from 'lucide-react';

interface SidebarProps {
  activeDrawing: string | null;
  onSelectDrawing: (id: string) => void;
  onClear: () => void;
  isMagnetActive: boolean;
  onToggleMagnet: () => void;
}

const Sidebar: React.FC<SidebarProps> = ({ 
  activeDrawing, onSelectDrawing, onClear, isMagnetActive, onToggleMagnet 
}) => {
  const tools = [
    { id: 'segment', icon: Pencil, title: 'Trend Line' },
    { id: 'fibonacci', icon: Layers, title: 'Fibonacci' },
    { id: 'priceRange', icon: Ruler, title: 'Measure (%)' }
  ];

  return (
    <aside className="w-14 border-r border-white/5 bg-[#080808] flex flex-col items-center py-4 gap-3 z-50">
      <button 
        onClick={() => onSelectDrawing('')} 
        className={`p-2.5 rounded-xl transition-all ${!activeDrawing ? 'bg-white/10 text-white' : 'text-white/20 hover:text-white'}`}
      >
        <MousePointer2 size={18} />
      </button>
      
      <div className="w-6 h-[1px] bg-white/5"></div>

      {tools.map(tool => (
        <button 
          key={tool.id} 
          onClick={() => onSelectDrawing(tool.id)} 
          className={`p-2.5 rounded-xl transition-all ${activeDrawing === tool.id ? 'bg-emerald-500 text-black shadow-[0_0_15px_rgba(16,185,129,0.4)]' : 'text-white/20 hover:bg-white/5'}`} 
          title={tool.title}
        >
          <tool.icon size={18} />
        </button>
      ))}

      <div className="w-6 h-[1px] bg-white/5"></div>

      {/* Magnet Tool: Essential for precision */}
      <button 
        onClick={onToggleMagnet} 
        className={`p-2.5 rounded-xl transition-all ${isMagnetActive ? 'bg-sky-500 text-black shadow-[0_0_15px_rgba(14,165,233,0.4)]' : 'text-white/20 hover:bg-white/5'}`}
        title="Magnet Mode (Snap to OHLC)"
      >
        <Magnet size={18} />
      </button>

      <button 
        onClick={onClear} 
        className="mt-auto p-2.5 rounded-xl text-rose-500/40 hover:bg-rose-500/10 hover:text-rose-500 transition-all"
        title="Clear All Drawings"
      >
        <Trash2 size={18} />
      </button>
    </aside>
  );
};

export default Sidebar;

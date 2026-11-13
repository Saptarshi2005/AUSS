import React, { useState } from 'react';
import {
  BookMarked,
  Search,
  ChevronRight,
  BookOpen,
  Printer,
  Download,
  CheckCircle2,
  Bookmark,
  Layers,
} from 'lucide-react';
import { HANDBOOK_CHAPTERS, HandbookChapter } from '../../data/handbookChapters';

export const TechnicalHandbookPage: React.FC = () => {
  const [selectedChapterId, setSelectedChapterId] = useState<string>(
    HANDBOOK_CHAPTERS[0]?.id || 'ch01'
  );
  const [searchTerm, setSearchTerm] = useState('');

  const activeChapter =
    HANDBOOK_CHAPTERS.find((c) => c.id === selectedChapterId) ||
    HANDBOOK_CHAPTERS[0];

  const filteredChapters = HANDBOOK_CHAPTERS.filter((c) => {
    return (
      c.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
      c.summary.toLowerCase().includes(searchTerm.toLowerCase())
    );
  });

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <BookMarked className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              26 · AUSS MASTER TECHNICAL ENGINEERING HANDBOOK
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              {HANDBOOK_CHAPTERS.length} CHAPTERS INDEXED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Primary Engineering Specification & Operational Guidelines (Document Reference #01)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => window.print()}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Printer className="w-3.5 h-3.5" />
            <span>PRINT CHAPTER</span>
          </button>
        </div>
      </div>

      {/* Main Grid: Chapter Index Sidebar (Left 30%) + Chapter Reader (Right 70%) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Chapters Index */}
        <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex items-center space-x-2 bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs">
            <Search className="w-3.5 h-3.5 text-slate-400" />
            <input
              type="text"
              placeholder="Search chapters..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="bg-transparent border-none text-white focus:outline-none w-full text-[11px]"
            />
          </div>

          <div className="space-y-1.5 max-h-[72vh] overflow-y-auto pr-1">
            {filteredChapters.map((ch, idx) => {
              const isSelected = ch.id === selectedChapterId;
              return (
                <div
                  key={ch.id}
                  onClick={() => setSelectedChapterId(ch.id)}
                  className={`p-2.5 rounded border cursor-pointer transition-all ${
                    isSelected
                      ? 'bg-cyan-950/60 border-cyan-500/80 text-white shadow-tactical-cyan'
                      : 'bg-naval-950 border-naval-800 text-slate-400 hover:text-white hover:border-naval-700'
                  }`}
                >
                  <div className="flex justify-between items-center text-[10px] text-cyan-tactical font-bold">
                    <span>CHAPTER {idx + 1}</span>
                    <span>{ch.id.toUpperCase()}</span>
                  </div>
                  <div className="font-sans text-xs font-semibold text-slate-200 mt-0.5 line-clamp-1">
                    {ch.title}
                  </div>
                  <div className="text-[10px] text-slate-500 font-sans line-clamp-2 mt-0.5">
                    {ch.summary}
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Chapter Reader Viewport */}
        <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded p-6 font-sans text-xs shadow-md space-y-4 max-h-[72vh] overflow-y-auto">
          {activeChapter && (
            <div className="space-y-4">
              <div className="border-b border-naval-750 pb-3">
                <span className="text-[10px] font-mono text-cyan-tactical font-bold uppercase tracking-widest">
                  AUSS Master Engineering Handbook · Section Reference
                </span>
                <h1 className="text-xl font-bold text-white mt-1 font-mono">
                  {activeChapter.title}
                </h1>
                <p className="text-slate-400 text-xs mt-1 leading-relaxed">
                  {activeChapter.summary}
                </p>
              </div>

              {/* Chapter Body Content */}
              <div className="prose prose-invert max-w-none text-slate-200 text-xs leading-relaxed font-sans space-y-3 whitespace-pre-line">
                {activeChapter.content}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

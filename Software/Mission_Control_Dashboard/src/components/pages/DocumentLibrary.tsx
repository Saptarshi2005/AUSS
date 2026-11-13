import React, { useState } from 'react';
import {
  BookOpen,
  Search,
  FileText,
  Download,
  ExternalLink,
  Tag,
  CheckCircle2,
  AlertCircle,
  FileSpreadsheet,
  ChevronRight,
  Layers,
  Book,
} from 'lucide-react';
import { ENGINEERING_DOCUMENTS_LIBRARY } from '../../data/documentsData';
import { HANDBOOK_CHAPTERS, HandbookChapter } from '../../data/handbookChapters';
import { DocumentCategory, EngineeringDocument } from '../../types/documents';

export const DocumentLibrary: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');
  const [selectedDoc, setSelectedDoc] = useState<EngineeringDocument | null>(ENGINEERING_DOCUMENTS_LIBRARY[0] || null);

  // In-app Handbook Chapter Reader Modal
  const [activeChapter, setActiveChapter] = useState<HandbookChapter | null>(null);

  const categories: ('ALL' | DocumentCategory)[] = [
    'ALL',
    '1. Master Engineering Handbook',
    '2. System Architecture',
    '3. Electronics and Power Architecture',
    '4. Schematic Circuit Diagrams',
    '5. Wiring and Pinout References',
    '6. Bill of Materials',
    '7. Pressure Hull and Mechanical Design',
    '8. Sensor Datasheets',
    '9. Embedded Software and Firmware',
    '10. ROS 2 and micro-ROS',
    '11. Navigation and Sensor Fusion',
    '12. Sonar, SLAM, and AI',
    '13. Communication and SATCOM',
    '14. Testing and Validation',
    '15. Safety and Failsafe Procedures',
    '16. Mission Reports and Maintenance Logs',
    '17. Research Papers and References',
  ];

  const filteredDocs = ENGINEERING_DOCUMENTS_LIBRARY.filter((doc) => {
    const matchesCategory = selectedCategory === 'ALL' || doc.category === selectedCategory;
    const matchesSearch =
      doc.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
      doc.summary.toLowerCase().includes(searchTerm.toLowerCase()) ||
      doc.fileName.toLowerCase().includes(searchTerm.toLowerCase()) ||
      doc.tags.some((t) => t.toLowerCase().includes(searchTerm.toLowerCase()));
    return matchesCategory && matchesSearch;
  });

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <BookOpen className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              ENGINEERING DOCUMENT LIBRARY & REFERENCE REPOSITORY
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            17 Structured Naval Engineering Categories • Real Workspace Document Corpus • In-App Chapter Reader
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => setActiveChapter(HANDBOOK_CHAPTERS[0])}
            className="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-mono font-bold text-xs flex items-center space-x-1.5 shadow-tactical-cyan"
          >
            <Book className="w-3.5 h-3.5" />
            <span>OPEN MASTER HANDBOOK READER</span>
          </button>
        </div>
      </div>

      {/* Search & Category Filter Toolbar */}
      <div className="grid grid-cols-1 md:grid-cols-12 gap-3">
        <div className="md:col-span-4 relative">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
          <input
            type="text"
            placeholder="Search documents, specifications, equations, tags..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full bg-naval-900 border border-naval-700 rounded-lg pl-9 pr-3 py-2 text-xs font-sans text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500"
          />
        </div>

        <div className="md:col-span-8 flex items-center overflow-x-auto space-x-1 bg-naval-950 p-1 rounded-lg border border-naval-750 font-mono text-[11px]">
          {categories.slice(0, 7).map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`px-2.5 py-1 rounded whitespace-nowrap transition-colors ${
                selectedCategory === cat ? 'bg-cyan-600 text-white font-bold' : 'text-slate-400 hover:text-white'
              }`}
            >
              {cat === 'ALL' ? 'ALL CATEGORIES' : cat.split('. ')[1] || cat}
            </button>
          ))}
          <select
            value={categories.slice(7).includes(selectedCategory as any) ? selectedCategory : ''}
            onChange={(e) => e.target.value && setSelectedCategory(e.target.value)}
            className="bg-naval-900 border border-naval-700 rounded px-2 py-1 text-slate-300 text-[11px]"
          >
            <option value="">More Categories (8-17)...</option>
            {categories.slice(7).map((cat) => (
              <option key={cat} value={cat}>
                {cat}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Main Grid: Left Document Cards (7 cols) + Right Detail Inspector (5 cols) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Document Cards List */}
        <div className="lg:col-span-7 space-y-2.5">
          <div className="text-[11px] font-mono text-slate-400 flex justify-between px-1">
            <span>SHOWING {filteredDocs.length} REGISTERED DOCUMENTS</span>
            <span>REPOSITORY TOTAL: {ENGINEERING_DOCUMENTS_LIBRARY.length} ENTRIES</span>
          </div>

          <div className="space-y-2 max-h-[580px] overflow-y-auto pr-1">
            {filteredDocs.map((doc) => {
              const isSelected = selectedDoc?.id === doc.id;
              const isAvailable = doc.status === 'VERIFIED_AVAILABLE';

              return (
                <div
                  key={doc.id}
                  onClick={() => setSelectedDoc(doc)}
                  className={`p-3 rounded-lg border cursor-pointer transition-all ${
                    isSelected
                      ? 'bg-naval-800 border-cyan-400 shadow-tactical-cyan'
                      : 'bg-naval-900 border-naval-700/80 hover:bg-naval-850'
                  }`}
                >
                  <div className="flex items-start justify-between gap-2 mb-1">
                    <div className="flex items-center space-x-2">
                      <span className={`px-1.5 py-0.2 rounded font-mono text-[9px] font-bold ${
                        doc.fileFormat === 'DOCX'
                          ? 'bg-blue-950 text-blue-300 border border-blue-800'
                          : doc.fileFormat === 'XLSX'
                          ? 'bg-emerald-950 text-emerald-300 border border-emerald-800'
                          : doc.fileFormat === 'PDF'
                          ? 'bg-red-950 text-red-300 border border-red-800'
                          : doc.fileFormat === 'PNG'
                          ? 'bg-purple-950 text-purple-300 border border-purple-800'
                          : 'bg-slate-800 text-slate-300'
                      }`}>
                        {doc.fileFormat}
                      </span>
                      <h4 className="font-sans font-semibold text-xs text-white leading-tight">
                        {doc.title}
                      </h4>
                    </div>

                    <span className={`px-1.5 py-0.2 rounded font-mono text-[9px] font-bold whitespace-nowrap ${
                      isAvailable
                        ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40'
                        : 'bg-amber-500/20 text-amber-300 border border-amber-500/40'
                    }`}>
                      {isAvailable ? 'AVAILABLE' : 'DOCUMENT REQUIRED'}
                    </span>
                  </div>

                  <p className="text-[11px] font-sans text-slate-300 line-clamp-2 mb-2 leading-relaxed">
                    {doc.summary}
                  </p>

                  <div className="flex flex-wrap items-center justify-between text-[10px] font-mono text-slate-400 pt-1 border-t border-naval-750">
                    <span className="text-cyan-400/90">{doc.category}</span>
                    <span>{doc.fileSizeStr} • {doc.lastUpdated}</span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Right Detail Inspector Panel */}
        <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          {selectedDoc ? (
            <div className="space-y-3">
              <div className="border-b border-naval-750 pb-2">
                <div className="flex items-center space-x-2 text-[10px] text-cyan-tactical mb-1 font-bold">
                  <span>{selectedDoc.id}</span>
                  <span>•</span>
                  <span>{selectedDoc.category}</span>
                </div>
                <h3 className="font-sans font-bold text-sm text-white leading-snug">
                  {selectedDoc.title}
                </h3>
              </div>

              <div className="space-y-2 text-[11px] text-slate-300">
                <div className="p-2.5 rounded bg-naval-950 border border-naval-750 space-y-1">
                  <div className="text-slate-400 text-[10px]">FILE DETAILS:</div>
                  <div>Filename: <strong className="text-white">{selectedDoc.fileName}</strong></div>
                  <div>File Size: <strong className="text-white">{selectedDoc.fileSizeStr}</strong></div>
                  <div>Version: <strong className="text-cyan-300">{selectedDoc.version}</strong></div>
                  <div>Last Updated: <strong className="text-white">{selectedDoc.lastUpdated}</strong></div>
                  <div>Author: <strong className="text-white">{selectedDoc.author}</strong></div>
                </div>

                <div className="p-2.5 rounded bg-naval-950 border border-naval-750 space-y-1">
                  <div className="text-slate-400 text-[10px]">DOCUMENT ABSTRACT:</div>
                  <p className="font-sans text-xs text-white leading-relaxed">
                    {selectedDoc.summary}
                  </p>
                </div>

                <div>
                  <div className="text-slate-400 text-[10px] mb-1">METADATA TAGS:</div>
                  <div className="flex flex-wrap gap-1">
                    {selectedDoc.tags.map((tg) => (
                      <span key={tg} className="px-1.5 py-0.5 rounded bg-naval-800 border border-naval-700 text-cyan-300 text-[10px]">
                        #{tg}
                      </span>
                    ))}
                  </div>
                </div>
              </div>

              {/* Action Buttons */}
              <div className="pt-2 border-t border-naval-750 space-y-2">
                {selectedDoc.id === 'DOC-01' ? (
                  <button
                    onClick={() => setActiveChapter(HANDBOOK_CHAPTERS[0])}
                    className="w-full py-2 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-mono font-bold text-xs flex items-center justify-center space-x-2 shadow-tactical-cyan"
                  >
                    <BookOpen className="w-4 h-4" />
                    <span>LAUNCH INTERACTIVE CHAPTER READER</span>
                  </button>
                ) : selectedDoc.status === 'VERIFIED_AVAILABLE' ? (
                  <button
                    onClick={() => alert(`Accessing file: ${selectedDoc.fileName} located in workspace.`)}
                    className="w-full py-2 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/40 font-mono font-bold text-xs flex items-center justify-center space-x-2"
                  >
                    <Download className="w-4 h-4" />
                    <span>DOWNLOAD / OPEN REFERENCE FILE</span>
                  </button>
                ) : (
                  <div className="p-2.5 rounded bg-amber-950/40 border border-amber-500/40 text-amber-300 text-[11px] text-center font-sans">
                    <strong>Document Required:</strong> This entry represents a formal test certification or regulatory permit awaiting completion during the next physical trial phase. No fabricated report is generated per Rule 8 & 15.
                  </div>
                )}
              </div>
            </div>
          ) : (
            <div className="text-center py-12 text-slate-500">
              Select a document from the left to view engineering metadata.
            </div>
          )}
        </div>
      </div>

      {/* IN-APP MASTER HANDBOOK CHAPTER READER MODAL */}
      {activeChapter && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
          <div className="bg-naval-900 border border-cyan-500/60 rounded-xl max-w-4xl w-full h-[85vh] flex flex-col shadow-2xl overflow-hidden font-sans">
            {/* Modal Header */}
            <div className="h-14 px-4 bg-naval-950 border-b border-naval-750 flex items-center justify-between font-mono">
              <div className="flex items-center space-x-2.5">
                <BookOpen className="w-5 h-5 text-cyan-tactical" />
                <span className="font-bold text-sm text-white truncate max-w-md">
                  {activeChapter.title}
                </span>
              </div>
              <button
                onClick={() => setActiveChapter(null)}
                className="px-2.5 py-1 rounded bg-naval-800 hover:bg-naval-750 text-slate-300 text-xs font-bold"
              >
                CLOSE [ESC]
              </button>
            </div>

            {/* Modal Body: Chapter Navigation Sidebar + Rich Text Content */}
            <div className="flex-1 flex overflow-hidden">
              {/* Left Chapter Selector */}
              <div className="w-64 bg-naval-950/90 border-r border-naval-750 p-2 overflow-y-auto space-y-1 font-mono text-xs">
                <div className="px-2 py-1 text-[10px] text-slate-400 font-bold uppercase tracking-wider">
                  TABLE OF CONTENTS
                </div>
                {HANDBOOK_CHAPTERS.map((ch) => (
                  <button
                    key={ch.id}
                    onClick={() => setActiveChapter(ch)}
                    className={`w-full text-left p-2 rounded text-[11px] transition-colors leading-snug ${
                      activeChapter.id === ch.id
                        ? 'bg-naval-750 text-cyan-tactical font-bold border-l-2 border-cyan-tactical'
                        : 'text-slate-300 hover:bg-naval-850'
                    }`}
                  >
                    {ch.title}
                  </button>
                ))}
              </div>

              {/* Right Chapter Content Area */}
              <div className="flex-1 p-6 overflow-y-auto space-y-4 bg-naval-900 text-slate-200">
                <h2 className="text-xl font-bold font-mono text-cyan-tactical border-b border-naval-750 pb-2">
                  {activeChapter.title}
                </h2>

                <div className="prose prose-invert max-w-none text-xs sm:text-sm font-sans leading-relaxed whitespace-pre-line space-y-3">
                  {activeChapter.content}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

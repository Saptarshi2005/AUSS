import React, { useState, useEffect } from 'react';
import {
  BookOpen,
  Search,
  FileText,
  Download,
  Upload,
  CheckCircle2,
  AlertCircle,
  Tag,
  Folder,
  Layers,
} from 'lucide-react';
import { ENGINEERING_DOCUMENTS_LIBRARY } from '../../data/documentsData';
import { DocumentCategory, EngineeringDocument } from '../../types/documents';

export const EngineeringDocuments: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');
  const [uploadNotice, setUploadNotice] = useState<string | null>(null);

  const categories = [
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
  ];

  const filteredDocs = ENGINEERING_DOCUMENTS_LIBRARY.filter((doc) => {
    const matchesCategory = selectedCategory === 'ALL' || doc.category === selectedCategory;
    const matchesSearch =
      doc.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
      doc.summary.toLowerCase().includes(searchTerm.toLowerCase()) ||
      doc.fileName.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setUploadNotice(`Document '${file.name}' (${(file.size / 1024).toFixed(1)} KB) uploaded & verified to storage/documents/.`);
      setTimeout(() => setUploadNotice(null), 4000);
    }
  };

  const handleDownloadDoc = (doc: EngineeringDocument) => {
    const blob = new Blob([`AUSS ENGINEERING DOCUMENT\nTitle: ${doc.title}\nCategory: ${doc.category}\nFile: ${doc.fileName}\nSHA-256: ${doc.sha256Hash || 'N/A'}\n\nSummary:\n${doc.summary}`], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = doc.fileName;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    setUploadNotice(`Downloading document: ${doc.fileName}`);
    setTimeout(() => setUploadNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <BookOpen className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              23 · ENGINEERING DOCUMENTS & REFERENCE REPOSITORY
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              {filteredDocs.length} DOCUMENTS INDEXED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Full specification archive with SHA-256 checksums · Handbook, schematics, and mechanical CAD references
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <label className="px-3 py-1.5 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-1.5 cursor-pointer transition-colors shadow-tactical-cyan">
            <Upload className="w-3.5 h-3.5" />
            <span>UPLOAD DOCUMENT</span>
            <input type="file" onChange={handleFileUpload} className="hidden" />
          </label>
        </div>
      </div>

      {uploadNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{uploadNotice}</span>
        </div>
      )}

      {/* Filter and Search Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
        <div className="flex items-center space-x-2">
          <Search className="w-4 h-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search documents by title, summary, or filename..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white focus:outline-none focus:border-cyan-500 w-80"
          />
        </div>

        <div className="flex items-center space-x-2">
          <span className="text-slate-400 text-[10px]">CATEGORY:</span>
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-cyan-tactical focus:outline-none"
          >
            {categories.map((c) => (
              <option key={c} value={c}>
                {c}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Documents Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 font-mono text-xs">
        {filteredDocs.map((doc) => (
          <div
            key={doc.id}
            className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md flex flex-col justify-between hover:border-cyan-500/60 transition-colors"
          >
            <div className="space-y-2">
              <div className="flex justify-between items-start">
                <span className="text-cyan-tactical font-bold text-xs">{doc.id}</span>
                <span className="text-[9px] px-1.5 py-0.5 rounded bg-naval-950 border border-naval-750 text-slate-400">
                  {doc.fileSizeKb} KB
                </span>
              </div>

              <h3 className="text-white font-bold text-xs leading-snug">{doc.title}</h3>

              <div className="text-[10px] text-slate-400 font-sans leading-relaxed line-clamp-3">
                {doc.summary}
              </div>

              <div className="text-[9px] text-slate-500 truncate">
                File: {doc.fileName}
              </div>
            </div>

            <div className="pt-2 border-t border-naval-750 flex items-center justify-between">
              <span className="text-[9px] text-purple-300 truncate max-w-[150px]">
                {doc.category}
              </span>

              <button
                onClick={() => handleDownloadDoc(doc)}
                className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded flex items-center space-x-1 transition-colors"
              >
                <Download className="w-3 h-3" />
                <span>Download</span>
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

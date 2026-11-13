import React, { useState } from 'react';
import {
  FileText,
  Filter,
  Download,
  Trash2,
  CheckCircle2,
  AlertTriangle,
  Search,
  Clock,
  Radio,
  Eye,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface LogEntry {
  id: string;
  timestamp: string;
  category: 'Comms' | 'Detection' | 'Alert' | 'Nav' | 'System';
  level: 'INFO' | 'WARN' | 'ERROR' | 'CRITICAL';
  message: string;
}

export const DataLogging: React.FC = () => {
  const { events } = useTelemetry();

  const [filterCategory, setFilterCategory] = useState<string>('ALL');
  const [searchTerm, setSearchTerm] = useState('');
  const [autoScroll, setAutoScroll] = useState(true);
  const [exportNotice, setExportNotice] = useState<string | null>(null);

  const logs: LogEntry[] = [
    {
      id: 'LOG-01',
      timestamp: 'T+01:06:13',
      category: 'Comms',
      level: 'INFO',
      message: 'ACOUSTIC THREAT_FRAME RECEIVED · SNR +14.8dB · 8 bytes bitfield parsed.',
    },
    {
      id: 'LOG-02',
      timestamp: 'T+01:06:10',
      category: 'Detection',
      level: 'WARN',
      message: 'DET-NO-005 FLS · model class diver · conf 0.82 · 26.8 m / -20.2° — unverified.',
    },
    {
      id: 'LOG-03',
      timestamp: 'T+01:06:10',
      category: 'Alert',
      level: 'CRITICAL',
      message: 'ALERT Contact requires operator review · DET-NO-005 · FLS · conf 0.82.',
    },
    {
      id: 'LOG-04',
      timestamp: 'T+00:54:30',
      category: 'Nav',
      level: 'INFO',
      message: 'Reached waypoint WP11 (80.0m, 180.0m, 14.0m) · Turning to leg 5.',
    },
    {
      id: 'LOG-05',
      timestamp: 'T+00:48:22',
      category: 'Detection',
      level: 'INFO',
      message: 'DET-NO-004 FLS · model class submerged pipe / debris · conf 0.64 · range 42.1m.',
    },
    {
      id: 'LOG-06',
      timestamp: 'T+00:35:10',
      category: 'System',
      level: 'INFO',
      message: 'Battery state of charge at 84.5% · Cell balance delta 0.02V · Temperature nominal.',
    },
    {
      id: 'LOG-07',
      timestamp: 'T+00:23:00',
      category: 'Nav',
      level: 'INFO',
      message: 'Ingress to Lawnmower survey grid Alpha · Depth hold active at 14.0m.',
    },
    {
      id: 'LOG-08',
      timestamp: 'T+00:12:30',
      category: 'Comms',
      level: 'INFO',
      message: 'Submerged depth 3.0m · Acoustic modem channel initialized · SATCOM isolated.',
    },
    {
      id: 'LOG-09',
      timestamp: 'T+00:07:45',
      category: 'Nav',
      level: 'INFO',
      message: 'Surface GNSS fix valid (HDOP 0.8) · Local odometry origin locked at (0, 0).',
    },
    {
      id: 'LOG-10',
      timestamp: 'T+00:00:15',
      category: 'System',
      level: 'INFO',
      message: 'Teensy 4.1 flight controller booted · Firmware v2.4.1 SITL · All subsystems nominal.',
    },
  ];

  const handleExportLogs = () => {
    const textContent =
      '# AUSS MISSION LOG EXPORT\n' +
      '# Mission ID: AUSS-SIM-001\n' +
      '# Export Date: 2026-10-30T12:59:34Z\n\n' +
      logs.map((l) => `[${l.timestamp}] [${l.category.toUpperCase()}] [${l.level}] ${l.message}`).join('\n');

    const blob = new Blob([textContent], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'AUSS_Mission_Logs.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    setExportNotice('Exported mission event logs to text file.');
    setTimeout(() => setExportNotice(null), 3000);
  };

  const filtered = logs.filter((l) => {
    const matchesCat = filterCategory === 'ALL' || l.category.toUpperCase() === filterCategory;
    const matchesSearch = l.message.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCat && matchesSearch;
  });

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <FileText className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              21 · SYSTEM AUDIT & MISSION EVENT LOGGING
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              {logs.length} EVENTS RECORDED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Chronological audit log matching command center console (Screenshot 2 & 3: Recent Logs & Events)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleExportLogs}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>EXPORT LOGS</span>
          </button>
        </div>
      </div>

      {exportNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{exportNotice}</span>
        </div>
      )}

      {/* Filter and Search Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
        <div className="flex items-center space-x-2">
          <Search className="w-4 h-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search event logs..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white focus:outline-none focus:border-cyan-500 w-64"
          />
        </div>

        <div className="flex items-center space-x-1">
          <span className="text-slate-400 text-[10px] mr-1">CATEGORY:</span>
          {['ALL', 'COMMS', 'DETECTION', 'ALERT', 'NAV', 'SYSTEM'].map((cat) => (
            <button
              key={cat}
              onClick={() => setFilterCategory(cat)}
              className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                filterCategory === cat ? 'bg-cyan-600 text-white' : 'bg-naval-950 text-slate-400 hover:text-white'
              }`}
            >
              {cat}
            </button>
          ))}
        </div>
      </div>

      {/* Logs Table (Matching Screenshot 2/3 style) */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md">
        <div className="space-y-2 max-h-[550px] overflow-y-auto pr-1">
          {filtered.map((l) => (
            <div
              key={l.id}
              className={`p-2.5 rounded border flex items-start space-x-3 transition-colors ${
                l.level === 'CRITICAL'
                  ? 'bg-red-950/40 border-red-800/80 text-red-200'
                  : l.level === 'WARN'
                  ? 'bg-amber-950/40 border-amber-800/80 text-amber-200'
                  : 'bg-naval-950/80 border-naval-800 text-slate-200 hover:border-naval-700'
              }`}
            >
              <span className="text-cyan-tactical font-bold flex-shrink-0 text-[11px]">{l.timestamp}</span>

              <span
                className={`px-1.5 py-0.2 rounded text-[9px] font-bold flex-shrink-0 ${
                  l.category === 'Comms'
                    ? 'bg-blue-950 text-blue-300 border border-blue-800'
                    : l.category === 'Detection'
                    ? 'bg-purple-950 text-purple-300 border border-purple-800'
                    : l.category === 'Alert'
                    ? 'bg-red-950 text-red-300 border border-red-800'
                    : 'bg-naval-800 text-slate-300'
                }`}
              >
                {l.category}
              </span>

              <div className="flex-1 font-sans text-xs leading-relaxed">
                {l.message}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

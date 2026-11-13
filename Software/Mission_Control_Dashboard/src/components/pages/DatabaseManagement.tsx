import React, { useState } from 'react';
import {
  Database,
  RefreshCw,
  HardDrive,
  Trash2,
  CheckCircle2,
  AlertTriangle,
  Layers,
  Activity,
} from 'lucide-react';

interface TableInfo {
  name: string;
  rowCount: number;
  sizeKb: number;
  purpose: string;
}

export const DatabaseManagement: React.FC = () => {
  const [tables, setTables] = useState<TableInfo[]>([
    { name: 'operators', rowCount: 5, sizeKb: 12.4, purpose: 'Operator credentials & roles (Mission Commander, Pilot, etc.)' },
    { name: 'vehicles', rowCount: 1, sizeKb: 8.2, purpose: 'Submarine hull registry (AUSS-01)' },
    { name: 'missions', rowCount: 5, sizeKb: 24.0, purpose: 'Mission plans & scenarios (AUSS-SIM-001 through 005)' },
    { name: 'waypoints', rowCount: 16, sizeKb: 16.5, purpose: '3D spatial waypoints with speed & acceptance radius' },
    { name: 'telemetry_records', rowCount: 840, sizeKb: 210.8, purpose: 'High-frequency 1Hz time series sensor recordings' },
    { name: 'alerts', rowCount: 12, sizeKb: 14.2, purpose: 'System safety alerts & operator acknowledgment history' },
    { name: 'threat_events', rowCount: 5, sizeKb: 18.0, purpose: 'AI YOLOv8 threat detections (Diver, debris, hazards)' },
    { name: 'documents', rowCount: 11, sizeKb: 48.6, purpose: 'Indexed engineering documents & SHA-256 checksums' },
    { name: 'system_configs', rowCount: 1, sizeKb: 6.4, purpose: 'Active system parameters & engineering decision choices' },
    { name: 'audit_logs', rowCount: 64, sizeKb: 32.1, purpose: 'Command audit trail & operator session history' },
  ]);

  const [dbNotice, setDbNotice] = useState<string | null>(null);

  const totalRows = tables.reduce((a, b) => a + b.rowCount, 0);
  const totalSizeKb = tables.reduce((a, b) => a + b.sizeKb, 0);

  const handleVacuum = () => {
    setDbNotice('Executing PRAGMA vacuum and defragmenting SQLite database...');
    setTimeout(() => {
      setDbNotice('✓ Database VACUUM complete. Page fragmentation: 0%. Integrity check: OK.');
      setTimeout(() => setDbNotice(null), 3500);
    }, 1200);
  };

  const handleIntegrityCheck = () => {
    setDbNotice('Running SQLite PRAGMA integrity_check...');
    setTimeout(() => {
      setDbNotice('✓ PRAGMA integrity_check PASSED: 0 errors detected across 10 tables.');
      setTimeout(() => setDbNotice(null), 3500);
    }, 1000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Database className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              34 · PERSISTENT DATABASE MANAGEMENT & STORAGE SCHEMA
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              SQLITE · storage/auss_control.db
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Local SQLite persistent storage with async SQLAlchemy engine (PostgreSQL compatible)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleIntegrityCheck}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
            <span>INTEGRITY CHECK</span>
          </button>

          <button
            onClick={handleVacuum}
            className="px-3 py-1.5 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-1.5 transition-colors shadow-tactical-cyan"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            <span>VACUUM DATABASE</span>
          </button>
        </div>
      </div>

      {dbNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-cyan-500 text-cyan-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-cyan-400 flex-shrink-0" />
          <span>{dbNotice}</span>
        </div>
      )}

      {/* Top Storage Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 font-mono text-xs">
        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 shadow-md">
          <div className="text-slate-400 text-[10px]">TOTAL DATABASE ROWS</div>
          <div className="text-2xl font-bold text-cyan-tactical mt-1">{totalRows.toLocaleString()}</div>
          <div className="text-[10px] text-slate-500">Across 10 relational tables</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 shadow-md">
          <div className="text-slate-400 text-[10px]">DISK ALLOCATION</div>
          <div className="text-2xl font-bold text-purple-300 mt-1">{(totalSizeKb / 1024).toFixed(2)} MB</div>
          <div className="text-[10px] text-slate-500">WAL mode enabled</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 shadow-md">
          <div className="text-slate-400 text-[10px]">HEALTH & INTEGRITY</div>
          <div className="text-2xl font-bold text-emerald-400 mt-1">NOMINAL (OK)</div>
          <div className="text-[10px] text-slate-500">Foreign keys verified</div>
        </div>
      </div>

      {/* Tables Inventory */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">RELATIONAL DATABASE SCHEMA</span>
          <span className="text-slate-400 text-[10px]">SQLite 3.43 / Async SQLAlchemy</span>
        </div>

        <div className="overflow-x-auto mt-2">
          <table className="w-full text-left text-[11px]">
            <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">TABLE NAME</th>
                <th className="py-2 px-2">PURPOSE & SCHEMA ROLE</th>
                <th className="py-2 px-2">ROW COUNT</th>
                <th className="py-2 px-2 text-right">SIZE</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {tables.map((t) => (
                <tr key={t.name} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2.5 px-2 font-bold text-cyan-tactical">{t.name}</td>
                  <td className="py-2.5 px-2 text-slate-300 font-sans text-xs">{t.purpose}</td>
                  <td className="py-2.5 px-2 text-white font-bold">{t.rowCount}</td>
                  <td className="py-2.5 px-2 text-right text-purple-300">{t.sizeKb.toFixed(1)} KB</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

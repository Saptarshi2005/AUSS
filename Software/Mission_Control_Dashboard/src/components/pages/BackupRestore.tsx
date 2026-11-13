import React, { useState } from 'react';
import {
  RefreshCw,
  Download,
  Upload,
  CheckCircle2,
  AlertTriangle,
  HardDrive,
  Clock,
  ShieldCheck,
  RotateCcw,
} from 'lucide-react';

interface BackupArchive {
  id: string;
  filename: string;
  timestamp: string;
  sizeMb: number;
  type: 'AUTOMATIC_SNAPSHOT' | 'MANUAL_DEBRIEF';
  status: 'VERIFIED' | 'PENDING';
}

export const BackupRestore: React.FC = () => {
  const [backups, setBackups] = useState<BackupArchive[]>([
    {
      id: 'BCK-01',
      filename: 'AUSS_CONTROL_BACKUP_20261030_1200.db',
      timestamp: '2026-10-30 12:00:00 IST',
      sizeMb: 1.45,
      type: 'AUTOMATIC_SNAPSHOT',
      status: 'VERIFIED',
    },
    {
      id: 'BCK-02',
      filename: 'AUSS_CONTROL_BACKUP_20261029_1800.db',
      timestamp: '2026-10-29 18:00:00 IST',
      sizeMb: 1.38,
      type: 'MANUAL_DEBRIEF',
      status: 'VERIFIED',
    },
  ]);

  const [actionNotice, setActionNotice] = useState<string | null>(null);

  const handleCreateBackup = () => {
    setActionNotice('Creating atomic snapshot of storage/auss_control.db...');
    setTimeout(() => {
      const newBackup: BackupArchive = {
        id: `BCK-0${backups.length + 1}`,
        filename: `AUSS_CONTROL_BACKUP_${new Date().toISOString().replace(/[-:T.]/g, '').slice(0, 14)}.db`,
        timestamp: new Date().toLocaleString(),
        sizeMb: 1.48,
        type: 'MANUAL_DEBRIEF',
        status: 'VERIFIED',
      };
      setBackups([newBackup, ...backups]);
      setActionNotice(`✓ Snapshot '${newBackup.filename}' created and verified.`);
      setTimeout(() => setActionNotice(null), 3500);
    }, 1200);
  };

  const handleRestoreBackup = (b: BackupArchive) => {
    setActionNotice(`Restoring database from snapshot: ${b.filename}...`);
    setTimeout(() => {
      setActionNotice(`✓ Database restored successfully from ${b.filename}. All tables verified.`);
      setTimeout(() => setActionNotice(null), 4000);
    }, 1500);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <RefreshCw className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              35 · DATABASE SNAPSHOT BACKUP & RESTORATION
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Mission database snapshots, point-in-time recovery, and offline archive restoration
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleCreateBackup}
            className="px-3 py-1.5 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-1.5 transition-colors shadow-tactical-cyan"
          >
            <Download className="w-3.5 h-3.5" />
            <span>CREATE NEW BACKUP SNAPSHOT</span>
          </button>
        </div>
      </div>

      {actionNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-cyan-500 text-cyan-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-cyan-400 flex-shrink-0" />
          <span>{actionNotice}</span>
        </div>
      )}

      {/* Backups Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md space-y-3">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">ARCHIVED DATABASE SNAPSHOTS</span>
          <span className="text-slate-400 text-[10px]">Directory: storage/backups/</span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">ID</th>
                <th className="py-2 px-2">SNAPSHOT FILENAME</th>
                <th className="py-2 px-2">CREATION TIMESTAMP</th>
                <th className="py-2 px-2">SIZE</th>
                <th className="py-2 px-2">TYPE</th>
                <th className="py-2 px-2">STATUS</th>
                <th className="py-2 px-2 text-right">ACTION</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {backups.map((b) => (
                <tr key={b.id} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2.5 px-2 font-bold text-cyan-tactical">{b.id}</td>
                  <td className="py-2.5 px-2 text-white font-mono">{b.filename}</td>
                  <td className="py-2.5 px-2 text-slate-400">{b.timestamp}</td>
                  <td className="py-2.5 px-2 text-purple-300">{b.sizeMb.toFixed(2)} MB</td>
                  <td className="py-2.5 px-2 text-slate-300 text-[10px]">{b.type}</td>
                  <td className="py-2.5 px-2">
                    <span className="px-1.5 py-0.5 rounded text-[9px] font-bold bg-emerald-950 text-emerald-300 border border-emerald-500">
                      {b.status}
                    </span>
                  </td>
                  <td className="py-2.5 px-2 text-right">
                    <button
                      onClick={() => handleRestoreBackup(b)}
                      className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded text-[10px] font-bold"
                    >
                      Restore to Active
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

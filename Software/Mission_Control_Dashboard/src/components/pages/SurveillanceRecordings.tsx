import React, { useState } from 'react';
import {
  Video,
  Download,
  Play,
  Trash2,
  Eye,
  CheckCircle2,
  Clock,
  HardDrive,
  FileText,
  Filter,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface RecordingItem {
  id: string;
  filename: string;
  sensorType: 'OPTICAL_HD' | 'FLS_ACOUSTIC' | 'THERMAL_PROPOSED' | 'BATHYMETRY';
  timestamp: string;
  duration: string;
  fileSizeMb: number;
  contactRef?: string;
  notes: string;
}

export const SurveillanceRecordings: React.FC = () => {
  const [recordings, setRecordings] = useState<RecordingItem[]>([
    {
      id: 'REC-20261030-01',
      filename: 'AUSS_FLS_SECTOR_TRANSECT_01.bin',
      sensorType: 'FLS_ACOUSTIC',
      timestamp: '2026-10-30 12:45:10 IST',
      duration: '18 min 42 s',
      fileSizeMb: 142.5,
      contactRef: 'DET-NO-005 (Diver)',
      notes: 'Raw acoustic beamform samples capturing diver contact bearing at -20.2 deg.',
    },
    {
      id: 'REC-20261030-02',
      filename: 'AUSS_OPTICAL_FWD_CLIP_05.mp4',
      sensorType: 'OPTICAL_HD',
      timestamp: '2026-10-30 12:50:35 IST',
      duration: '04 min 15 s',
      fileSizeMb: 68.2,
      contactRef: 'DET-NO-005',
      notes: 'Sony IMX477 optical feed with 1500lm strobe illumination burst.',
    },
    {
      id: 'REC-20261030-03',
      filename: 'AUSS_BATHYMETRY_GRID_BASIN.csv',
      sensorType: 'BATHYMETRY',
      timestamp: '2026-10-30 12:20:00 IST',
      duration: '35 min 00 s',
      fileSizeMb: 12.8,
      notes: 'Water Linked DVL A50 bottom-track point cloud with Keller depth profile.',
    },
    {
      id: 'REC-20261030-04',
      filename: 'AUSS_SURFACE_SURVEILLANCE_FLIR.raw',
      sensorType: 'THERMAL_PROPOSED',
      timestamp: '2026-10-30 12:05:12 IST',
      duration: '02 min 10 s',
      fileSizeMb: 18.4,
      notes: 'Pre-dive surface perimeter radiometric LWIR capture (Proposed hardware).',
    },
  ]);

  const [filterType, setFilterType] = useState<string>('ALL');
  const [activePlayback, setActivePlayback] = useState<RecordingItem | null>(null);
  const [downloadMsg, setDownloadMsg] = useState<string | null>(null);

  const handleDownload = (rec: RecordingItem) => {
    // Generate dummy downloadable file for user demonstration
    const blob = new Blob([`AUSS RECORDING ARCHIVE: ${rec.filename}\nTimestamp: ${rec.timestamp}\nType: ${rec.sensorType}\nSize: ${rec.fileSizeMb}MB`], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = rec.filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    setDownloadMsg(`Downloading recording: ${rec.filename}`);
    setTimeout(() => setDownloadMsg(null), 3000);
  };

  const filtered = recordings.filter((r) => {
    if (filterType === 'ALL') return true;
    return r.sensorType === filterType;
  });

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Video className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              11 · SURVEILLANCE RECORDINGS & SENSOR ARCHIVES
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              4 FILES ARCHIVED (241.9 MB)
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Onboard MicroSD NVMe storage sync (Samsung 980 500GB NVMe M.2 SSD - Handbook BOM §4.2)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <div className="flex bg-naval-950 border border-naval-750 rounded p-0.5 text-xs font-mono">
            {['ALL', 'FLS_ACOUSTIC', 'OPTICAL_HD', 'BATHYMETRY'].map((t) => (
              <button
                key={t}
                onClick={() => setFilterType(t)}
                className={`px-2 py-1 rounded transition-colors text-[10px] font-bold ${
                  filterType === t ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
                }`}
              >
                {t.replace('_', ' ')}
              </button>
            ))}
          </div>
        </div>
      </div>

      {downloadMsg && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{downloadMsg}</span>
        </div>
      )}

      {/* Main Recordings Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">SYNCHRONIZED SURVEILLANCE MEDIA LOG</span>
          <span className="text-slate-400 text-[10px]">Storage Partition: /mnt/nvme/recordings (18% used)</span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">ID</th>
                <th className="py-2 px-2">FILENAME</th>
                <th className="py-2 px-2">TYPE</th>
                <th className="py-2 px-2">TIMESTAMP</th>
                <th className="py-2 px-2">DURATION</th>
                <th className="py-2 px-2">SIZE</th>
                <th className="py-2 px-2">CONTACT REF</th>
                <th className="py-2 px-2 text-right">ACTION</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {filtered.map((r) => (
                <tr key={r.id} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2 px-2 font-bold text-cyan-tactical">{r.id}</td>
                  <td className="py-2 px-2 text-white font-mono">{r.filename}</td>
                  <td className="py-2 px-2">
                    <span className="px-1.5 py-0.5 rounded text-[9px] bg-naval-950 border border-naval-750 text-slate-300">
                      {r.sensorType}
                    </span>
                  </td>
                  <td className="py-2 px-2 text-slate-400">{r.timestamp}</td>
                  <td className="py-2 px-2">{r.duration}</td>
                  <td className="py-2 px-2 text-purple-300">{r.fileSizeMb.toFixed(1)} MB</td>
                  <td className="py-2 px-2">
                    {r.contactRef ? (
                      <span className="text-red-400 font-bold">{r.contactRef}</span>
                    ) : (
                      <span className="text-slate-500">—</span>
                    )}
                  </td>
                  <td className="py-2 px-2 text-right">
                    <div className="flex justify-end space-x-1.5">
                      <button
                        onClick={() => setActivePlayback(r)}
                        className="px-2 py-1 bg-naval-800 hover:bg-naval-700 text-cyan-tactical rounded flex items-center space-x-1"
                        title="Preview"
                      >
                        <Play className="w-3 h-3" />
                        <span>View</span>
                      </button>
                      <button
                        onClick={() => handleDownload(r)}
                        className="px-2 py-1 bg-naval-800 hover:bg-naval-700 text-slate-200 rounded flex items-center space-x-1"
                        title="Download"
                      >
                        <Download className="w-3 h-3" />
                        <span>Save</span>
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Playback Modal */}
      {activePlayback && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-naval-900 border border-naval-700 rounded-lg max-w-2xl w-full p-4 space-y-3 font-mono text-xs shadow-2xl">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-sm">{activePlayback.filename}</span>
              <button
                onClick={() => setActivePlayback(null)}
                className="text-slate-400 hover:text-white font-bold text-base px-2"
              >
                ✕
              </button>
            </div>

            <div className="aspect-video bg-black rounded border border-naval-800 flex flex-col items-center justify-center p-6 text-center space-y-2">
              <Video className="w-10 h-10 text-cyan-tactical animate-pulse" />
              <div className="text-sm font-bold text-white">PLAYBACK STREAM READY</div>
              <div className="text-[11px] text-slate-400 max-w-md font-sans">
                {activePlayback.notes}
              </div>
            </div>

            <div className="flex justify-between items-center pt-2">
              <span className="text-slate-400 text-[10px]">
                {activePlayback.sensorType} · {activePlayback.duration} · {activePlayback.fileSizeMb} MB
              </span>
              <button
                onClick={() => handleDownload(activePlayback)}
                className="px-3 py-1.5 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-bold flex items-center space-x-1"
              >
                <Download className="w-3.5 h-3.5" />
                <span>DOWNLOAD FILE</span>
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

import React, { useState } from 'react';
import {
  Target,
  Crosshair,
  ShieldAlert,
  CheckCircle2,
  XCircle,
  AlertTriangle,
  Cpu,
  Layers,
  Filter,
  Eye,
  RefreshCw,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface ThreatRecord {
  id: string;
  sensor: 'FLS' | 'OPTICAL' | 'MAGNETIC';
  timestamp: string;
  modelClass: string;
  confidence: number;
  rangeM: number;
  bearingDeg: number;
  priority: 'HIGH' | 'MEDIUM' | 'LOW';
  reviewStatus: 'UNVERIFIED' | 'VALIDATED_THREAT' | 'FALSE_ALARM' | 'RECLASSIFIED';
  notes?: string;
}

export const ThreatDetectionPage: React.FC = () => {
  const { threats: contextThreats, acknowledgeEvent } = useTelemetry();

  const [threatList, setThreatList] = useState<ThreatRecord[]>([
    {
      id: 'DET-NO-005',
      sensor: 'FLS',
      timestamp: 'T+01:06:10',
      modelClass: 'diver (unvalidated)',
      confidence: 0.82,
      rangeM: 26.8,
      bearingDeg: -20.2,
      priority: 'HIGH',
      reviewStatus: 'UNVERIFIED',
      notes: 'Irregular kinematic return with periodic acoustic Doppler signature matching diver flipper motion.',
    },
    {
      id: 'DET-NO-004',
      sensor: 'FLS',
      timestamp: 'T+00:48:22',
      modelClass: 'submerged pipe / debris',
      confidence: 0.64,
      rangeM: 42.1,
      bearingDeg: 14.0,
      priority: 'LOW',
      reviewStatus: 'FALSE_ALARM',
      notes: 'Stationary cylindrical structure on seabed. No movement detected over 5 ping cycles.',
    },
    {
      id: 'DET-NO-003',
      sensor: 'MAGNETIC',
      timestamp: 'T+00:32:15',
      modelClass: 'mooring anchor chain',
      confidence: 0.77,
      rangeM: 18.5,
      bearingDeg: -45.0,
      priority: 'MEDIUM',
      reviewStatus: 'RECLASSIFIED',
      notes: 'Strong ferromagnetic deflection verified by 3-axis magnetometer.',
    },
    {
      id: 'DET-NO-002',
      sensor: 'FLS',
      timestamp: 'T+00:19:40',
      modelClass: 'biological school',
      confidence: 0.45,
      rangeM: 31.0,
      bearingDeg: 5.5,
      priority: 'LOW',
      reviewStatus: 'FALSE_ALARM',
      notes: 'Dispersed low-density acoustic return drifting with tidal current.',
    },
    {
      id: 'DET-NO-001',
      sensor: 'OPTICAL',
      timestamp: 'T+00:09:12',
      modelClass: 'concrete mooring block',
      confidence: 0.91,
      rangeM: 12.0,
      bearingDeg: -10.0,
      priority: 'LOW',
      reviewStatus: 'RECLASSIFIED',
      notes: 'Identified as known navigation hazard at harbour waypoint 1.',
    },
  ]);

  const [selectedThreatId, setSelectedThreatId] = useState<string>('DET-NO-005');
  const [filterPriority, setFilterPriority] = useState<string>('ALL');
  const [actionNotice, setActionNotice] = useState<string | null>(null);

  const activeThreat = threatList.find((t) => t.id === selectedThreatId) || threatList[0];

  const handleUpdateStatus = (id: string, newStatus: 'VALIDATED_THREAT' | 'FALSE_ALARM' | 'RECLASSIFIED') => {
    setThreatList((prev) =>
      prev.map((t) => (t.id === id ? { ...t, reviewStatus: newStatus } : t))
    );
    setActionNotice(`Threat ${id} status updated to: ${newStatus}`);
    setTimeout(() => setActionNotice(null), 3000);
  };

  const filteredList = threatList.filter((t) => {
    if (filterPriority === 'ALL') return true;
    return t.priority === filterPriority;
  });

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Target className="w-5 h-5 text-red-400" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              09 · AI UNDERWATER THREAT DETECTION & CLASSIFICATION
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-red-950/80 border border-red-500/80 text-red-300">
              YOLOV8 TENSORRT ACTIVE
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Edge Inference Engine on NVIDIA Jetson Orin Nano · Multimodal Sensor Fusion (Sonar + Optical + Magnetic)
          </p>
        </div>

        <div className="flex items-center space-x-2 font-mono text-xs">
          <div className="px-2 py-1 bg-naval-950 border border-naval-750 rounded text-slate-300">
            Jetson DLA: <span className="text-cyan-tactical font-bold">62%</span>
          </div>
          <div className="px-2 py-1 bg-naval-950 border border-naval-750 rounded text-slate-300">
            Latency: <span className="text-emerald-400 font-bold">14.2 ms</span>
          </div>
        </div>
      </div>

      {actionNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{actionNotice}</span>
        </div>
      )}

      {/* Main Grid: Active Contact Card (Matching Screenshot 2) + Threat Table */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Contact Review Card (Matching Screenshot 2 Left/Top) */}
        <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">LATEST CONTACT INSPECTION</span>
            <span
              className={`px-2 py-0.5 rounded text-[9px] font-bold ${
                activeThreat.reviewStatus === 'UNVERIFIED'
                  ? 'bg-amber-950 text-amber-300 border border-amber-500'
                  : activeThreat.reviewStatus === 'VALIDATED_THREAT'
                  ? 'bg-red-950 text-red-300 border border-red-500'
                  : 'bg-emerald-950 text-emerald-300 border border-emerald-500'
              }`}
            >
              {activeThreat.reviewStatus}
            </span>
          </div>

          {/* Contact Visual Snapshot with Bounding Box */}
          <div className="relative w-full h-44 bg-naval-950 rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            {/* Murky underwater canvas preview */}
            <div className="w-full h-full bg-gradient-to-b from-slate-900 via-teal-950 to-black flex items-center justify-center relative">
              {/* Diver bounding box */}
              <div className="w-24 h-20 border-2 border-pink-400/80 bg-pink-500/10 flex items-center justify-center relative">
                <div className="w-6 h-10 bg-black/60 rounded-full blur-[1px]" />
                <span className="absolute -top-4 left-0 text-[8px] bg-pink-900 text-pink-200 px-1 rounded">
                  diver {activeThreat.confidence.toFixed(2)}
                </span>
              </div>
            </div>

            <div className="absolute top-2 left-2 bg-black/70 px-2 py-0.5 rounded text-[9px] text-slate-300">
              {activeThreat.id} · {activeThreat.sensor} · {activeThreat.timestamp}
            </div>
          </div>

          <div className="space-y-2">
            <div className="text-sm font-bold text-white uppercase">
              POSSIBLE CONTACT: {activeThreat.modelClass}
            </div>
            <div className="text-[11px] text-slate-300 font-sans">
              Model confidence: <strong className="text-cyan-tactical font-mono">{activeThreat.confidence.toFixed(2)}</strong>
            </div>
            <div className="text-[11px] text-slate-300 font-mono">
              Range: <strong className="text-white">{activeThreat.rangeM.toFixed(1)} m</strong> · Bearing: <strong className="text-white">{activeThreat.bearingDeg.toFixed(1)}° rel</strong>
            </div>
            <div className="inline-block px-2 py-0.5 rounded text-[10px] font-bold bg-red-950 text-red-300 border border-red-800">
              PRIORITY {activeThreat.priority}
            </div>

            <p className="text-[10px] text-slate-500 font-sans italic pt-1">
              "Model confidence is not the probability that an object is dangerous."
            </p>
          </div>

          {/* Operator Action Buttons (Part 28 compliant: real state changes) */}
          <div className="pt-2 border-t border-naval-750 flex flex-wrap gap-2">
            <button
              onClick={() => handleUpdateStatus(activeThreat.id, 'VALIDATED_THREAT')}
              className="px-3 py-1.5 bg-red-600 hover:bg-red-500 text-white rounded font-mono text-[11px] font-bold transition-colors"
            >
              VALIDATE THREAT
            </button>
            <button
              onClick={() => handleUpdateStatus(activeThreat.id, 'FALSE_ALARM')}
              className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 text-slate-300 border border-naval-700 rounded font-mono text-[11px] transition-colors"
            >
              FALSE ALARM
            </button>
            <button
              onClick={() => handleUpdateStatus(activeThreat.id, 'RECLASSIFIED')}
              className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 text-slate-300 border border-naval-700 rounded font-mono text-[11px] transition-colors"
            >
              RECLASSIFY
            </button>
          </div>
        </div>

        {/* Threat Table (Right 70%) */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">DETECTED CONTACTS REGISTRY</span>
            <div className="flex items-center space-x-1 text-[10px]">
              <span className="text-slate-400">FILTER:</span>
              {(['ALL', 'HIGH', 'MEDIUM', 'LOW'] as const).map((p) => (
                <button
                  key={p}
                  onClick={() => setFilterPriority(p)}
                  className={`px-1.5 py-0.5 rounded ${
                    filterPriority === p ? 'bg-cyan-600 text-white font-bold' : 'bg-naval-950 text-slate-400'
                  }`}
                >
                  {p}
                </button>
              ))}
            </div>
          </div>

          <div className="overflow-x-auto max-h-[460px] overflow-y-auto">
            <table className="w-full text-left text-[11px]">
              <thead className="sticky top-0 bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
                <tr>
                  <th className="py-2 px-2">ID</th>
                  <th className="py-2 px-2">SENSOR</th>
                  <th className="py-2 px-2">TIME</th>
                  <th className="py-2 px-2">MODEL CLASS</th>
                  <th className="py-2 px-2">CONF</th>
                  <th className="py-2 px-2">RANGE / BRG</th>
                  <th className="py-2 px-2">PRIORITY</th>
                  <th className="py-2 px-2">STATUS</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                {filteredList.map((t) => (
                  <tr
                    key={t.id}
                    onClick={() => setSelectedThreatId(t.id)}
                    className={`cursor-pointer transition-colors ${
                      selectedThreatId === t.id
                        ? 'bg-cyan-950/40 border-l-2 border-cyan-400'
                        : 'hover:bg-naval-850/60'
                    }`}
                  >
                    <td className="py-2 px-2 font-bold text-cyan-tactical">{t.id}</td>
                    <td className="py-2 px-2 text-slate-400">{t.sensor}</td>
                    <td className="py-2 px-2">{t.timestamp}</td>
                    <td className="py-2 px-2 text-white font-sans">{t.modelClass}</td>
                    <td className="py-2 px-2 text-cyan-300 font-bold">{t.confidence.toFixed(2)}</td>
                    <td className="py-2 px-2">{t.rangeM.toFixed(1)}m / {t.bearingDeg > 0 ? '+' : ''}{t.bearingDeg.toFixed(1)}°</td>
                    <td className="py-2 px-2">
                      <span
                        className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                          t.priority === 'HIGH'
                            ? 'bg-red-950 text-red-300 border border-red-800'
                            : t.priority === 'MEDIUM'
                            ? 'bg-amber-950 text-amber-300 border border-amber-800'
                            : 'bg-naval-950 text-slate-400'
                        }`}
                      >
                        {t.priority}
                      </span>
                    </td>
                    <td className="py-2 px-2">
                      <span className="text-[10px] text-slate-300">{t.reviewStatus}</span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};

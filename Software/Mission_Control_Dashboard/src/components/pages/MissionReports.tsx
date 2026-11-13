import React, { useState } from 'react';
import {
  FileSpreadsheet,
  Download,
  Eye,
  CheckCircle2,
  Calendar,
  Clock,
  MapPin,
  ShieldAlert,
  Layers,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface MissionRecord {
  id: string;
  name: string;
  date: string;
  duration: string;
  distanceM: number;
  maxDepthM: number;
  socConsumedPct: number;
  threatsCount: number;
  outcome: 'SUCCESSFUL' | 'FAILSAFE_TRIGGERED' | 'ABORTED';
  operator: string;
}

export const MissionReports: React.FC = () => {
  const { setActiveScenario } = useTelemetry();

  const [missions, setMissions] = useState<MissionRecord[]>([
    {
      id: 'AUSS-SIM-001',
      name: 'Harbour survey patrol — nominal',
      date: '2026-10-30',
      duration: '01:52:00',
      distanceM: 2420,
      maxDepthM: 14.2,
      socConsumedPct: 22.7,
      threatsCount: 1,
      outcome: 'SUCCESSFUL',
      operator: 'Duty Operator (Mission Operator)',
    },
    {
      id: 'AUSS-SIM-002',
      name: 'Deep water navigation transect',
      date: '2026-10-29',
      duration: '01:30:00',
      distanceM: 3100,
      maxDepthM: 24.5,
      socConsumedPct: 34.0,
      threatsCount: 0,
      outcome: 'SUCCESSFUL',
      operator: 'Lt. Commander V. Sharma',
    },
    {
      id: 'AUSS-SIM-003',
      name: 'Diver intruder contact interception',
      date: '2026-10-28',
      duration: '00:45:00',
      distanceM: 950,
      maxDepthM: 12.0,
      socConsumedPct: 18.2,
      threatsCount: 2,
      outcome: 'SUCCESSFUL',
      operator: 'Surveillance Officer K. Nair',
    },
    {
      id: 'AUSS-SIM-004',
      name: 'Critical low-battery failsafe ascent',
      date: '2026-10-27',
      duration: '01:00:00',
      distanceM: 1400,
      maxDepthM: 16.0,
      socConsumedPct: 80.0,
      threatsCount: 0,
      outcome: 'FAILSAFE_TRIGGERED',
      operator: 'Systems Engineer R. Patel',
    },
    {
      id: 'AUSS-SIM-005',
      name: 'Acoustic modem packet loss dropout',
      date: '2026-10-26',
      duration: '00:40:00',
      distanceM: 800,
      maxDepthM: 10.5,
      socConsumedPct: 12.5,
      threatsCount: 0,
      outcome: 'FAILSAFE_TRIGGERED',
      operator: 'Duty Operator',
    },
  ]);

  const [selectedMissionId, setSelectedMissionId] = useState<string>('AUSS-SIM-001');
  const [loadNotice, setLoadNotice] = useState<string | null>(null);

  const activeMission = missions.find((m) => m.id === selectedMissionId) || missions[0];

  const handleLoadMission = (m: MissionRecord) => {
    setActiveScenario(m.id);
    setSelectedMissionId(m.id);
    setLoadNotice(`Loaded mission dataset: ${m.id} (${m.name}) into active replay buffer.`);
    setTimeout(() => setLoadNotice(null), 3500);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <FileSpreadsheet className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              27 · COMPLETED MISSION LOGS & SORTIE ARCHIVE
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              5 MISSIONS ARCHIVED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Mission debrief history, telemetry recordings, and post-mission certification archives
          </p>
        </div>
      </div>

      {loadNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{loadNotice}</span>
        </div>
      )}

      {/* Main Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">MISSION ID</th>
                <th className="py-2 px-2">NAME / PROFILE</th>
                <th className="py-2 px-2">DATE</th>
                <th className="py-2 px-2">DURATION</th>
                <th className="py-2 px-2">DISTANCE</th>
                <th className="py-2 px-2">MAX DEPTH</th>
                <th className="py-2 px-2">THREATS</th>
                <th className="py-2 px-2">OUTCOME</th>
                <th className="py-2 px-2 text-right">ACTION</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {missions.map((m) => (
                <tr
                  key={m.id}
                  className={`hover:bg-naval-850/60 transition-colors ${
                    selectedMissionId === m.id ? 'bg-cyan-950/30' : ''
                  }`}
                >
                  <td className="py-2.5 px-2 font-bold text-cyan-tactical">{m.id}</td>
                  <td className="py-2.5 px-2 text-white font-sans text-xs">{m.name}</td>
                  <td className="py-2.5 px-2 text-slate-400">{m.date}</td>
                  <td className="py-2.5 px-2">{m.duration}</td>
                  <td className="py-2.5 px-2">{m.distanceM} m</td>
                  <td className="py-2.5 px-2 text-cyan-300">{m.maxDepthM} m</td>
                  <td className="py-2.5 px-2">
                    {m.threatsCount > 0 ? (
                      <span className="text-red-400 font-bold">{m.threatsCount} Contact</span>
                    ) : (
                      <span className="text-slate-500">None</span>
                    )}
                  </td>
                  <td className="py-2.5 px-2">
                    <span
                      className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                        m.outcome === 'SUCCESSFUL'
                          ? 'bg-emerald-950 text-emerald-300 border border-emerald-500'
                          : 'bg-amber-950 text-amber-300 border border-amber-500'
                      }`}
                    >
                      {m.outcome}
                    </span>
                  </td>
                  <td className="py-2.5 px-2 text-right">
                    <button
                      onClick={() => handleLoadMission(m)}
                      className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded text-[10px] font-bold"
                    >
                      Load in Replay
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

import React, { useState } from 'react';
import {
  Route,
  Plus,
  Trash2,
  Upload,
  Download,
  CheckCircle2,
  AlertTriangle,
  Play,
  RotateCcw,
  Zap,
  Clock,
  Layers,
  MapPin,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { Waypoint } from '../../types/mission';

interface PlannerWaypoint {
  id: string;
  name: string;
  x: number;
  y: number;
  depth: number;
  speed: number;
  description: string;
}

export const MissionPlanning: React.FC = () => {
  const { missionPlan, operatingMode } = useTelemetry();

  const [missionName, setMissionName] = useState('AUSS-PLAN-003 Harbour Perimeter Sweep');
  const [targetSpeed, setTargetSpeed] = useState(0.75); // m/s
  const [maxDepth, setMaxDepth] = useState(20); // m
  const [safetyReserveSoc, setSafetyReserveSoc] = useState(20); // %

  const [waypoints, setWaypoints] = useState<PlannerWaypoint[]>([
    { id: 'WP-01', x: 0, y: 0, depth: 0, speed: 0.5, name: 'Launch Point', description: 'Surface launch and comms check' },
    { id: 'WP-02', x: 50, y: 30, depth: 8, speed: 0.7, name: 'Descent Gate Alpha', description: 'Dive to operational depth' },
    { id: 'WP-03', x: 150, y: 30, depth: 14, speed: 0.8, name: 'Transect Start', description: 'Activate FLS sonar array' },
    { id: 'WP-04', x: 250, y: 30, depth: 14, speed: 0.8, name: 'Transect Leg 1', description: 'Forward sweep leg' },
    { id: 'WP-05', x: 250, y: 70, depth: 14, speed: 0.6, name: 'Turn Gate 1', description: 'Cross-track transition' },
    { id: 'WP-06', x: 50, y: 70, depth: 14, speed: 0.8, name: 'Transect Leg 2', description: 'Reverse sweep leg' },
    { id: 'WP-07', x: 0, y: 0, depth: 0, speed: 0.5, name: 'Recovery Station', description: 'Surface and deploy SATCOM beacon' },
  ]);

  const [statusMessage, setStatusMessage] = useState<string | null>(null);

  // Computed estimates based on handbook §4.4
  const totalDistanceM = waypoints.reduce((acc, wp, idx) => {
    if (idx === 0) return 0;
    const prev = waypoints[idx - 1];
    const dist = Math.hypot(wp.x - prev.x, wp.y - prev.y, wp.depth - prev.depth);
    return acc + dist;
  }, 0);

  const estimatedDurationMinutes = Math.round((totalDistanceM / targetSpeed) / 60);
  const estimatedEnergyWh = Math.round((estimatedDurationMinutes / 60) * 65); // 65W nominal draw
  const estimatedSocUsed = Math.round((estimatedEnergyWh / 504) * 100);

  const isPowerSafe = (100 - estimatedSocUsed) >= safetyReserveSoc;
  const isDepthSafe = waypoints.every((wp) => wp.depth <= maxDepth);

  const handleAddWaypoint = () => {
    const last = waypoints[waypoints.length - 1] || { x: 0, y: 0, depth: 10 };
    const newWp: PlannerWaypoint = {
      id: `WP-${String(waypoints.length + 1).padStart(2, '0')}`,
      x: last.x + 30,
      y: last.y + 30,
      depth: 14,
      speed: targetSpeed,
      name: `Waypoint ${waypoints.length + 1}`,
      description: 'Survey patrol coordinate',
    };
    setWaypoints([...waypoints, newWp]);
  };

  const handleRemoveWaypoint = (idx: number) => {
    setWaypoints(waypoints.filter((_, i) => i !== idx));
  };

  const handleUploadToSub = () => {
    setStatusMessage('Uploading mission plan to Teensy 4.1 flight controller via ROS 2 action...');
    setTimeout(() => {
      setStatusMessage('✓ Mission plan validated & loaded into vehicle execution buffer.');
      setTimeout(() => setStatusMessage(null), 4000);
    }, 1200);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Route className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              03 · MISSION PLANNING & ENVELOPE VALIDATION
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Mission trajectory definition, depth envelope constraint validation, and battery reserve budgeting (Handbook §4.4)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleUploadToSub}
            className="px-3 py-1.5 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-1.5 transition-colors shadow-tactical-cyan"
          >
            <Upload className="w-3.5 h-3.5" />
            <span>TRANSMIT PLAN TO VEHICLE</span>
          </button>
        </div>
      </div>

      {statusMessage && (
        <div className="p-2.5 rounded bg-naval-900 border border-cyan-500 text-cyan-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-cyan-400 flex-shrink-0" />
          <span>{statusMessage}</span>
        </div>
      )}

      {/* Validation Banner */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-3">
        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
          <div className="text-slate-400 text-[10px]">TOTAL PATH LENGTH</div>
          <div className="text-lg font-bold text-white mt-1">{totalDistanceM.toFixed(1)} m</div>
          <div className="text-[10px] text-slate-500">{waypoints.length} defined waypoints</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
          <div className="text-slate-400 text-[10px]">ESTIMATED RUNTIME</div>
          <div className="text-lg font-bold text-cyan-tactical mt-1">{estimatedDurationMinutes} min</div>
          <div className="text-[10px] text-slate-500">at {targetSpeed} m/s cruise speed</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
          <div className="text-slate-400 text-[10px]">ESTIMATED ENERGY DRAIN</div>
          <div className="text-lg font-bold text-purple-300 mt-1">{estimatedEnergyWh} Wh ({estimatedSocUsed}% SOC)</div>
          <div className={`text-[10px] ${isPowerSafe ? 'text-emerald-400' : 'text-red-400 font-bold'}`}>
            {isPowerSafe ? `✓ Safe (${100 - estimatedSocUsed}% remaining)` : '⚠ Failsafe reserve violated!'}
          </div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
          <div className="text-slate-400 text-[10px]">ENVELOPE VALIDATION</div>
          <div className={`text-base font-bold mt-1 ${isDepthSafe ? 'text-emerald-400' : 'text-red-400'}`}>
            {isDepthSafe ? 'ALL CONSTRAINTS PASS' : 'DEPTH EXCEEDED'}
          </div>
          <div className="text-[10px] text-slate-500">Max envelope: {maxDepth} m (Hull limit 30m)</div>
        </div>
      </div>

      {/* Waypoint Editor Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <div className="flex items-center space-x-2">
            <span className="font-bold text-white text-xs">WAYPOINT SEQUENCE DEFINITION</span>
            <span className="text-[10px] text-slate-400 font-normal">Editable coordinates (metres relative to launch)</span>
          </div>
          <button
            onClick={handleAddWaypoint}
            className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded text-xs flex items-center space-x-1"
          >
            <Plus className="w-3.5 h-3.5" />
            <span>Add Waypoint</span>
          </button>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">ID</th>
                <th className="py-2 px-2">LABEL / MISSION TASK</th>
                <th className="py-2 px-2">X POS (m)</th>
                <th className="py-2 px-2">Y POS (m)</th>
                <th className="py-2 px-2">TARGET DEPTH (m)</th>
                <th className="py-2 px-2">SPEED (m/s)</th>
                <th className="py-2 px-2 text-right">ACTION</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {waypoints.map((wp, idx) => (
                <tr key={wp.id} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2 px-2 font-bold text-cyan-tactical">{wp.id}</td>
                  <td className="py-2 px-2">
                    <input
                      type="text"
                      value={wp.name}
                      onChange={(e) => {
                        const next = [...waypoints];
                        next[idx].name = e.target.value;
                        setWaypoints(next);
                      }}
                      className="bg-naval-950 border border-naval-750 rounded px-2 py-0.5 text-white w-48 text-[11px]"
                    />
                  </td>
                  <td className="py-2 px-2">
                    <input
                      type="number"
                      value={wp.x}
                      onChange={(e) => {
                        const next = [...waypoints];
                        next[idx].x = Number(e.target.value);
                        setWaypoints(next);
                      }}
                      className="bg-naval-950 border border-naval-750 rounded px-2 py-0.5 text-white w-20 text-[11px]"
                    />
                  </td>
                  <td className="py-2 px-2">
                    <input
                      type="number"
                      value={wp.y}
                      onChange={(e) => {
                        const next = [...waypoints];
                        next[idx].y = Number(e.target.value);
                        setWaypoints(next);
                      }}
                      className="bg-naval-950 border border-naval-750 rounded px-2 py-0.5 text-white w-20 text-[11px]"
                    />
                  </td>
                  <td className="py-2 px-2">
                    <input
                      type="number"
                      value={wp.depth}
                      onChange={(e) => {
                        const next = [...waypoints];
                        next[idx].depth = Number(e.target.value);
                        setWaypoints(next);
                      }}
                      className="bg-naval-950 border border-naval-750 rounded px-2 py-0.5 text-white w-20 text-[11px]"
                    />
                  </td>
                  <td className="py-2 px-2">
                    <input
                      type="number"
                      step="0.1"
                      value={wp.speed || targetSpeed}
                      onChange={(e) => {
                        const next = [...waypoints];
                        next[idx].speed = Number(e.target.value);
                        setWaypoints(next);
                      }}
                      className="bg-naval-950 border border-naval-750 rounded px-2 py-0.5 text-white w-20 text-[11px]"
                    />
                  </td>
                  <td className="py-2 px-2 text-right">
                    <button
                      onClick={() => handleRemoveWaypoint(idx)}
                      disabled={waypoints.length <= 2}
                      className="text-slate-500 hover:text-red-400 disabled:opacity-30 transition-colors p-1"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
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

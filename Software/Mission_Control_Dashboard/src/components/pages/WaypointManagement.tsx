import React, { useState } from 'react';
import {
  MapPin,
  Plus,
  Trash2,
  ArrowUp,
  ArrowDown,
  Download,
  Upload,
  CheckCircle2,
  Edit,
  Save,
  RotateCcw,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { Waypoint } from '../../types/mission';

interface ExtendedWaypoint {
  id: string;
  name: string;
  x: number;
  y: number;
  depth: number;
  speed: number;
  acceptanceRadius: number; // metres
  loiterTimeS: number;      // seconds
  actionCommand: 'CRUISE' | 'SURVEY_FLS' | 'LOITER_INSPECT' | 'SURFACE_BROACH';
  status: 'COMPLETED' | 'ACTIVE' | 'PENDING';
}

export const WaypointManagement: React.FC = () => {
  const { missionPlan } = useTelemetry();

  const [waypoints, setWaypoints] = useState<ExtendedWaypoint[]>([
    { id: 'WP-01', name: 'Launch & Systems Check', x: 0, y: 0, depth: 0, speed: 0.5, acceptanceRadius: 5, loiterTimeS: 300, actionCommand: 'CRUISE', status: 'COMPLETED' },
    { id: 'WP-02', name: 'Descent Ingress', x: 40, y: 30, depth: 6, speed: 0.7, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'COMPLETED' },
    { id: 'WP-03', name: 'Basin West Entry', x: 100, y: 60, depth: 14, speed: 0.75, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'SURVEY_FLS', status: 'COMPLETED' },
    { id: 'WP-04', name: 'Transect Line 1E', x: 240, y: 60, depth: 14, speed: 0.8, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'SURVEY_FLS', status: 'COMPLETED' },
    { id: 'WP-05', name: 'Transect Turn 1', x: 240, y: 90, depth: 14, speed: 0.6, acceptanceRadius: 5, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'COMPLETED' },
    { id: 'WP-06', name: 'Transect Line 2W', x: 80, y: 90, depth: 14, speed: 0.8, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'SURVEY_FLS', status: 'COMPLETED' },
    { id: 'WP-07', name: 'Transect Turn 2', x: 80, y: 120, depth: 14, speed: 0.6, acceptanceRadius: 5, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'COMPLETED' },
    { id: 'WP-08', name: 'Transect Line 3E', x: 240, y: 120, depth: 14, speed: 0.8, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'SURVEY_FLS', status: 'COMPLETED' },
    { id: 'WP-09', name: 'Transect Turn 3', x: 240, y: 150, depth: 14, speed: 0.6, acceptanceRadius: 5, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'COMPLETED' },
    { id: 'WP-10', name: 'Transect Line 4W', x: 80, y: 150, depth: 14, speed: 0.8, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'SURVEY_FLS', status: 'COMPLETED' },
    { id: 'WP-11', name: 'Transect Turn 4', x: 80, y: 180, depth: 14, speed: 0.6, acceptanceRadius: 5, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'COMPLETED' },
    { id: 'WP-12', name: 'Mid-Basin Survey Zone', x: 160, y: 180, depth: 14, speed: 0.75, acceptanceRadius: 4, loiterTimeS: 0, actionCommand: 'SURVEY_FLS', status: 'ACTIVE' },
    { id: 'WP-13', name: 'Diver Contact Anomaly Loiter', x: 190, y: 195, depth: 12, speed: 0.4, acceptanceRadius: 3, loiterTimeS: 600, actionCommand: 'LOITER_INSPECT', status: 'PENDING' },
    { id: 'WP-14', name: 'Basin Exit Corridor', x: 60, y: 140, depth: 8, speed: 0.7, acceptanceRadius: 5, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'PENDING' },
    { id: 'WP-15', name: 'Surface Ascent Point', x: 20, y: 40, depth: 0, speed: 0.5, acceptanceRadius: 6, loiterTimeS: 180, actionCommand: 'SURFACE_BROACH', status: 'PENDING' },
    { id: 'WP-16', name: 'Recovery Dock Homing', x: 0, y: 0, depth: 1.5, speed: 0.4, acceptanceRadius: 1.5, loiterTimeS: 0, actionCommand: 'CRUISE', status: 'PENDING' },
  ]);

  const [notification, setNotification] = useState<string | null>(null);

  const moveUp = (idx: number) => {
    if (idx === 0) return;
    const next = [...waypoints];
    const temp = next[idx - 1];
    next[idx - 1] = next[idx];
    next[idx] = temp;
    setWaypoints(next);
  };

  const moveDown = (idx: number) => {
    if (idx === waypoints.length - 1) return;
    const next = [...waypoints];
    const temp = next[idx + 1];
    next[idx + 1] = next[idx];
    next[idx] = temp;
    setWaypoints(next);
  };

  const handleDelete = (idx: number) => {
    setWaypoints(waypoints.filter((_, i) => i !== idx));
  };

  const handleExportCSV = () => {
    const csvContent = "data:text/csv;charset=utf-8," 
      + "ID,Name,X_m,Y_m,Depth_m,Speed_mps,Radius_m,Loiter_s,Action,Status\n"
      + waypoints.map(w => `${w.id},${w.name},${w.x},${w.y},${w.depth},${w.speed},${w.acceptanceRadius},${w.loiterTimeS},${w.actionCommand},${w.status}`).join("\n");
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", "AUSS_Waypoints_Export.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    setNotification('Waypoints exported to CSV file.');
    setTimeout(() => setNotification(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <MapPin className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              05 · WAYPOINT MANAGEMENT & MISSION SEQUENCING
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              16 WAYPOINTS DEFINED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Full waypoint trajectory catalog · Tolerance radii, target speeds, and payload action commands (Handbook §5.4)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleExportCSV}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>EXPORT CSV</span>
          </button>
        </div>
      </div>

      {notification && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{notification}</span>
        </div>
      )}

      {/* Main Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">SEQUENTIAL NAVIGATION WAYPOINT ROSTER</span>
          <span className="text-slate-400 text-[10px]">Active Trajectory: WP12</span>
        </div>

        <div className="overflow-x-auto max-h-[550px] overflow-y-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="sticky top-0 bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">SEQ</th>
                <th className="py-2 px-2">ID</th>
                <th className="py-2 px-2">LABEL / PURPOSE</th>
                <th className="py-2 px-2">X (m)</th>
                <th className="py-2 px-2">Y (m)</th>
                <th className="py-2 px-2">DEPTH (m)</th>
                <th className="py-2 px-2">SPEED</th>
                <th className="py-2 px-2">RADIUS</th>
                <th className="py-2 px-2">LOITER</th>
                <th className="py-2 px-2">ACTION</th>
                <th className="py-2 px-2">STATUS</th>
                <th className="py-2 px-2 text-right">REORDER</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {waypoints.map((wp, idx) => {
                const isActive = wp.status === 'ACTIVE';
                const isPassed = wp.status === 'COMPLETED';

                return (
                  <tr
                    key={wp.id}
                    className={`transition-colors ${
                      isActive
                        ? 'bg-cyan-950/40 border-l-2 border-cyan-400 font-semibold'
                        : isPassed
                        ? 'text-slate-400 hover:bg-naval-850/40'
                        : 'text-slate-200 hover:bg-naval-850/60'
                    }`}
                  >
                    <td className="py-2 px-2 font-mono text-slate-500">{idx + 1}</td>
                    <td className="py-2 px-2 font-bold text-cyan-tactical">{wp.id}</td>
                    <td className="py-2 px-2 font-sans text-xs">{wp.name}</td>
                    <td className="py-2 px-2">{wp.x.toFixed(1)}</td>
                    <td className="py-2 px-2">{wp.y.toFixed(1)}</td>
                    <td className="py-2 px-2 text-cyan-300">{wp.depth.toFixed(1)}</td>
                    <td className="py-2 px-2">{wp.speed.toFixed(1)} m/s</td>
                    <td className="py-2 px-2">±{wp.acceptanceRadius} m</td>
                    <td className="py-2 px-2">{wp.loiterTimeS > 0 ? `${wp.loiterTimeS}s` : '—'}</td>
                    <td className="py-2 px-2">
                      <span className="px-1.5 py-0.5 rounded text-[9px] bg-naval-950 border border-naval-750 text-slate-300">
                        {wp.actionCommand}
                      </span>
                    </td>
                    <td className="py-2 px-2">
                      <span
                        className={`px-2 py-0.5 rounded text-[9px] font-bold ${
                          isActive
                            ? 'bg-cyan-500 text-black animate-pulse'
                            : isPassed
                            ? 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                            : 'bg-naval-800 text-slate-400'
                        }`}
                      >
                        {wp.status}
                      </span>
                    </td>
                    <td className="py-2 px-2 text-right">
                      <div className="flex justify-end space-x-1">
                        <button
                          onClick={() => moveUp(idx)}
                          disabled={idx === 0}
                          className="p-1 hover:text-cyan-tactical disabled:opacity-20 transition-colors"
                          title="Move Up"
                        >
                          <ArrowUp className="w-3.5 h-3.5" />
                        </button>
                        <button
                          onClick={() => moveDown(idx)}
                          disabled={idx === waypoints.length - 1}
                          className="p-1 hover:text-cyan-tactical disabled:opacity-20 transition-colors"
                          title="Move Down"
                        >
                          <ArrowDown className="w-3.5 h-3.5" />
                        </button>
                        <button
                          onClick={() => handleDelete(idx)}
                          disabled={waypoints.length <= 2}
                          className="p-1 hover:text-red-400 disabled:opacity-20 transition-colors"
                          title="Delete"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

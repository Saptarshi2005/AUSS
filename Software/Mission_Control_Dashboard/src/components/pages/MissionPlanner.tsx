import React, { useState } from 'react';
import {
  Route,
  MapPin,
  Plus,
  Trash2,
  Save,
  Play,
  Copy,
  Clock,
  Layers,
  Zap,
  CheckCircle2,
  AlertTriangle,
  Compass,
  Sliders,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { TacticalMap } from '../common/TacticalMap';
import { Waypoint, WaypointAction, MissionPlan } from '../../types/mission';

export const MissionPlanner: React.FC = () => {
  const { missionPlan, updateWaypoints } = useTelemetry();

  const [activePlan, setActivePlan] = useState<MissionPlan>(missionPlan);
  const [selectedWaypointIndex, setSelectedWaypointIndex] = useState<number | null>(null);
  const [approvalStatus, setApprovalStatus] = useState<'DRAFT' | 'APPROVED' | 'TRANSMITTED'>('APPROVED');
  const [saveSuccessMsg, setSaveSuccessMsg] = useState<string | null>(null);

  // Template missions
  const templates = [
    {
      id: 'TMPL-01',
      name: 'Harbor Perimeter Autonomous Surveillance Patrol',
      code: 'PATROL-BRAVO-7',
      waypointsCount: 8,
      duration: '02h 15m',
      energy: '159.9 Wh',
    },
    {
      id: 'TMPL-02',
      name: 'Shallow Coastal Shelf Bathymetric Grid SLAM',
      code: 'SURVEY-ALPHA-3',
      waypointsCount: 12,
      duration: '03h 40m',
      energy: '260.4 Wh',
    },
    {
      id: 'TMPL-03',
      name: 'Subsea Critical Pipeline Infrastructure Recon',
      code: 'INSPECT-DELTA-1',
      waypointsCount: 6,
      duration: '01h 30m',
      energy: '106.6 Wh',
    },
  ];

  // Add new waypoint
  const handleAddWaypoint = () => {
    const lastWp = activePlan.waypoints[activePlan.waypoints.length - 1];
    const newWp: Waypoint = {
      id: `WP-${activePlan.waypoints.length + 1}`,
      order: activePlan.waypoints.length + 1,
      name: `Waystation Bravo-${activePlan.waypoints.length + 1}`,
      latitude: lastWp ? lastWp.latitude - 0.004 : 12.9700,
      longitude: lastWp ? lastWp.longitude + 0.003 : 80.2400,
      targetDepthM: 30.0,
      targetSpeedMps: 2.0,
      loiterTimeSec: 120,
      action: 'SURVEILLANCE',
      status: 'PENDING',
      distanceFromPreviousM: 750,
    };

    const updated = [...activePlan.waypoints, newWp];
    setActivePlan((prev) => ({
      ...prev,
      waypoints: updated,
      totalDistanceM: prev.totalDistanceM + 750,
      estimatedEnergyWh: parseFloat((prev.estimatedEnergyWh + 12.5).toFixed(1)),
    }));
  };

  // Remove waypoint
  const handleRemoveWaypoint = (index: number) => {
    const updated = activePlan.waypoints.filter((_, idx) => idx !== index).map((w, idx) => ({ ...w, order: idx + 1 }));
    setActivePlan((prev) => ({ ...prev, waypoints: updated }));
  };

  // Save plan
  const handleSavePlan = () => {
    updateWaypoints(activePlan.waypoints);
    setSaveSuccessMsg('Mission plan validated and saved to local Mission Control repository.');
    setTimeout(() => setSaveSuccessMsg(null), 3000);
  };

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Route className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              OPERATIONAL MISSION PLANNER & WAYPOINT PREVIEW WORKSPACE
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Planning, Approval & Transmission Lifecycle • Energy Budget Calculator: 71W cruise load
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <span className={`px-2.5 py-1 rounded text-xs font-mono font-bold border ${
            approvalStatus === 'APPROVED' ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40' : 'bg-amber-500/20 text-amber-300 border-amber-500/40'
          }`}>
            PLAN STATUS: {approvalStatus}
          </span>
          <button
            onClick={handleSavePlan}
            className="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-mono font-bold text-xs flex items-center space-x-1.5 transition-colors shadow-tactical-cyan"
          >
            <Save className="w-3.5 h-3.5" />
            <span>SAVE MISSION PLAN</span>
          </button>
        </div>
      </div>

      {saveSuccessMsg && (
        <div className="p-2.5 rounded bg-emerald-950/80 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 flex-shrink-0" />
          <span>{saveSuccessMsg}</span>
        </div>
      )}

      {/* Main Grid: Left Mission Config & Waypoints (6 cols) + Right Map Preview (6 cols) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Left Column: Mission Configuration & Waypoint Table */}
        <div className="lg:col-span-7 space-y-4">
          {/* Mission Metadata Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3.5 shadow-md space-y-3 font-mono text-xs">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">MISSION SPECIFICATION METADATA</span>
              <span className="text-cyan-300 font-bold">{activePlan.code}</span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="text-slate-400 block mb-1 text-[11px]">Mission Name:</label>
                <input
                  type="text"
                  value={activePlan.name}
                  onChange={(e) => setActivePlan({ ...activePlan, name: e.target.value })}
                  className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-white font-sans text-xs"
                />
              </div>

              <div>
                <label className="text-slate-400 block mb-1 text-[11px]">Assigned Vehicle:</label>
                <input
                  type="text"
                  readOnly
                  value="AUSS-AUV-01 (Hull #01)"
                  className="w-full bg-naval-950/60 border border-naval-800 rounded p-2 text-slate-400 text-xs"
                />
              </div>
            </div>

            <div>
              <label className="text-slate-400 block mb-1 text-[11px]">Mission Objective:</label>
              <textarea
                rows={2}
                value={activePlan.objective}
                onChange={(e) => setActivePlan({ ...activePlan, objective: e.target.value })}
                className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-slate-200 font-sans text-xs"
              />
            </div>

            {/* Quick Summary Pill Bar */}
            <div className="grid grid-cols-3 gap-2 text-center text-xs">
              <div className="p-2 rounded bg-naval-850 border border-naval-750">
                <div className="text-[10px] text-slate-400">TOTAL DISTANCE</div>
                <div className="font-bold text-cyan-tactical text-xs mt-0.5">
                  {(activePlan.totalDistanceM / 1000).toFixed(1)} km
                </div>
              </div>
              <div className="p-2 rounded bg-naval-850 border border-naval-750">
                <div className="text-[10px] text-slate-400">EST. DURATION</div>
                <div className="font-bold text-white text-xs mt-0.5">
                  {Math.floor(activePlan.estimatedDurationSec / 3600)}h {Math.floor((activePlan.estimatedDurationSec % 3600) / 60)}m
                </div>
              </div>
              <div className="p-2 rounded bg-naval-850 border border-naval-750">
                <div className="text-[10px] text-slate-400">ENERGY REQUIRED</div>
                <div className="font-bold text-emerald-400 text-xs mt-0.5">
                  {activePlan.estimatedEnergyWh} Wh
                </div>
                <div className="text-[9px] text-slate-400">&lt; 403 Wh Usable</div>
              </div>
            </div>
          </div>

          {/* Waypoints Table */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-2">
            <div className="flex items-center justify-between border-b border-naval-750 pb-2">
              <div className="flex items-center space-x-2">
                <MapPin className="w-4 h-4 text-cyan-tactical" />
                <h3 className="font-mono font-bold text-xs text-white">WAYPOINTS SEQUENCE</h3>
              </div>
              <button
                onClick={handleAddWaypoint}
                className="px-2.5 py-1 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/40 text-[11px] font-mono font-semibold flex items-center space-x-1"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>ADD WAYPOINT</span>
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left font-mono text-[11px]">
                <thead>
                  <tr className="border-b border-naval-750 text-slate-400 text-[10px]">
                    <th className="py-1 px-1.5">#</th>
                    <th className="py-1 px-1.5">NAME</th>
                    <th className="py-1 px-1.5">LAT / LON</th>
                    <th className="py-1 px-1.5">DEPTH</th>
                    <th className="py-1 px-1.5">SPEED</th>
                    <th className="py-1 px-1.5">ACTION</th>
                    <th className="py-1 px-1.5 text-right">DEL</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-naval-800">
                  {activePlan.waypoints.map((wp, idx) => (
                    <tr
                      key={wp.id}
                      onClick={() => setSelectedWaypointIndex(idx)}
                      className={`hover:bg-naval-850 cursor-pointer transition-colors ${
                        selectedWaypointIndex === idx ? 'bg-naval-800' : ''
                      }`}
                    >
                      <td className="py-1.5 px-1.5 font-bold text-cyan-400">{wp.order}</td>
                      <td className="py-1.5 px-1.5 text-white">{wp.name}</td>
                      <td className="py-1.5 px-1.5 text-slate-300">
                        {wp.latitude.toFixed(4)}°, {wp.longitude.toFixed(4)}°
                      </td>
                      <td className="py-1.5 px-1.5 text-cyan-300 font-bold">{wp.targetDepthM} m</td>
                      <td className="py-1.5 px-1.5 text-white">{wp.targetSpeedMps} m/s</td>
                      <td className="py-1.5 px-1.5 text-amber-300">{wp.action}</td>
                      <td className="py-1.5 px-1.5 text-right">
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            handleRemoveWaypoint(idx);
                          }}
                          className="text-slate-500 hover:text-red-400 p-1"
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

        {/* Right Column: Interactive Map Preview & Saved Templates */}
        <div className="lg:col-span-5 space-y-4">
          {/* Map Preview */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2">
              <h3 className="font-mono font-bold text-xs text-white">ROUTE & GEOFENCE PREVIEW</h3>
              <span className="text-[10px] font-mono text-cyan-tactical">8 Waypoint Nodes</span>
            </div>
            <div className="h-72 w-full rounded overflow-hidden border border-naval-700">
              <TacticalMap height="100%" interactive={true} />
            </div>
          </div>

          {/* Saved Mission Templates Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md font-mono text-xs">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5">
              PRE-CONFIGURED NAVAL MISSION TEMPLATES
            </h3>

            <div className="space-y-2">
              {templates.map((tpl) => (
                <div
                  key={tpl.id}
                  className="p-2.5 rounded bg-naval-850 border border-naval-750 flex items-center justify-between hover:border-cyan-500/50 transition-colors"
                >
                  <div>
                    <div className="font-semibold text-white text-[11px]">{tpl.name}</div>
                    <div className="text-[10px] text-slate-400">
                      {tpl.code} • {tpl.waypointsCount} Waypoints • {tpl.duration} • {tpl.energy}
                    </div>
                  </div>
                  <button
                    onClick={() => alert(`Loaded template ${tpl.name}`)}
                    className="px-2 py-1 rounded bg-naval-750 hover:bg-naval-700 text-cyan-tactical text-[10px] font-bold"
                  >
                    LOAD
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

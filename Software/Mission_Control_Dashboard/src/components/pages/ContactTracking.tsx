import React, { useState } from 'react';
import {
  Crosshair,
  Compass,
  Activity,
  AlertTriangle,
  Layers,
  CheckCircle2,
  Filter,
  Eye,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface ContactTrack {
  trackId: string;
  sourceDetectionId: string;
  classification: string;
  rangeM: number;
  bearingDeg: number;
  rangeRateMps: number; // dR/dt
  bearingRateDegps: number; // dB/dt
  estSpeedMps: number;
  estCourseDeg: number;
  cpaM: number;
  tcpaS: number;
  trackQuality: number; // 0.0 - 1.0
  status: 'TRACKING' | 'COASTING' | 'LOST';
}

export const ContactTracking: React.FC = () => {
  const { navigation } = useTelemetry();

  const [tracks, setTracks] = useState<ContactTrack[]>([
    {
      trackId: 'TRK-01',
      sourceDetectionId: 'DET-NO-005',
      classification: 'Diver Contact (Unvalidated)',
      rangeM: 26.8,
      bearingDeg: -20.2,
      rangeRateMps: -0.35, // closing in
      bearingRateDegps: 0.12,
      estSpeedMps: 0.65,
      estCourseDeg: 145.0,
      cpaM: 14.2,
      tcpaS: 68,
      trackQuality: 0.88,
      status: 'TRACKING',
    },
    {
      trackId: 'TRK-02',
      sourceDetectionId: 'DET-NO-003',
      classification: 'Anchor Chain Hazard',
      rangeM: 18.5,
      bearingDeg: -45.0,
      rangeRateMps: 0.0, // stationary
      bearingRateDegps: -0.45,
      estSpeedMps: 0.0,
      estCourseDeg: 0.0,
      cpaM: 18.5,
      tcpaS: 0,
      trackQuality: 0.95,
      status: 'TRACKING',
    },
    {
      trackId: 'TRK-03',
      sourceDetectionId: 'DET-NO-004',
      classification: 'Submerged Pipeline',
      rangeM: 42.1,
      bearingDeg: 14.0,
      rangeRateMps: 0.72, // receding
      bearingRateDegps: -0.10,
      estSpeedMps: 0.0,
      estCourseDeg: 0.0,
      cpaM: 42.1,
      tcpaS: 0,
      trackQuality: 0.74,
      status: 'COASTING',
    },
  ]);

  const [selectedTrackId, setSelectedTrackId] = useState<string>('TRK-01');

  const activeTrack = tracks.find((t) => t.trackId === selectedTrackId) || tracks[0];

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Crosshair className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              10 · TACTICAL CONTACT TRACKING & KINEMATICS
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-cyan-950 border border-cyan-500/80 text-cyan-300">
              KALMAN TRACK FILTER ACTIVE
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Closest Point of Approach (CPA) & Time-to-CPA (TCPA) Collision Avoidance Solutions (Handbook §5.5)
          </p>
        </div>

        <div className="font-mono text-xs text-right">
          <div className="text-slate-400 text-[10px]">ACTIVE TARGET TRACKS</div>
          <div className="text-base font-bold text-emerald-400">{tracks.length} TARGETS UNDER SURVEILLANCE</div>
        </div>
      </div>

      {/* Main Grid: Track Vector Display & Track Table */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Track Kinematics Card */}
        <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">KINEMATIC SOLUTION: {activeTrack.trackId}</span>
            <span className="px-2 py-0.5 rounded text-[9px] font-bold bg-cyan-950 text-cyan-300 border border-cyan-400">
              {activeTrack.status}
            </span>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-2">
            <div className="text-sm font-bold text-cyan-tactical">{activeTrack.classification}</div>
            <div className="text-[10px] text-slate-400">Linked Detection ID: {activeTrack.sourceDetectionId}</div>
          </div>

          <div className="grid grid-cols-2 gap-2 text-[11px]">
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">CURRENT RANGE</div>
              <div className="text-base font-bold text-white mt-0.5">{activeTrack.rangeM.toFixed(1)} m</div>
              <div className="text-[9px] text-slate-500">Bearing: {activeTrack.bearingDeg.toFixed(1)}°</div>
            </div>

            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">CLOSING SPEED (dR/dt)</div>
              <div className={`text-base font-bold mt-0.5 ${activeTrack.rangeRateMps < 0 ? 'text-red-400' : 'text-slate-300'}`}>
                {activeTrack.rangeRateMps.toFixed(2)} m/s
              </div>
              <div className="text-[9px] text-slate-500">{activeTrack.rangeRateMps < 0 ? 'CLOSING IN' : 'RECEDING'}</div>
            </div>

            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">CLOSEST APPROACH (CPA)</div>
              <div className="text-base font-bold text-amber-400 mt-0.5">{activeTrack.cpaM.toFixed(1)} m</div>
              <div className="text-[9px] text-slate-500">Safe clearance: &gt;10m</div>
            </div>

            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">TIME TO CPA (TCPA)</div>
              <div className="text-base font-bold text-cyan-tactical mt-0.5">
                {activeTrack.tcpaS > 0 ? `${activeTrack.tcpaS} s` : 'N/A'}
              </div>
              <div className="text-[9px] text-slate-500">Interception window</div>
            </div>
          </div>

          <div className="bg-naval-950 p-2.5 rounded border border-naval-800 space-y-1">
            <div className="flex justify-between text-[11px]">
              <span className="text-slate-400">Kalman Track Confidence:</span>
              <span className="text-emerald-400 font-bold">{(activeTrack.trackQuality * 100).toFixed(0)}%</span>
            </div>
            <div className="w-full bg-naval-900 rounded-full h-1.5 overflow-hidden">
              <div
                className="bg-emerald-400 h-full"
                style={{ width: `${activeTrack.trackQuality * 100}%` }}
              />
            </div>
          </div>
        </div>

        {/* Tracks Table (Right 70%) */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">MULTI-TARGET TRACK REGISTER</span>
            <span className="text-slate-400 text-[10px]">Tracking Mode: IMM (Interacting Multiple Model)</span>
          </div>

          <div className="overflow-x-auto max-h-[460px] overflow-y-auto">
            <table className="w-full text-left text-[11px]">
              <thead className="sticky top-0 bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
                <tr>
                  <th className="py-2 px-2">TRACK ID</th>
                  <th className="py-2 px-2">TARGET CLASS</th>
                  <th className="py-2 px-2">RANGE (m)</th>
                  <th className="py-2 px-2">BEARING</th>
                  <th className="py-2 px-2">EST SPEED</th>
                  <th className="py-2 px-2">CPA (m)</th>
                  <th className="py-2 px-2">TCPA</th>
                  <th className="py-2 px-2">STATUS</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                {tracks.map((t) => (
                  <tr
                    key={t.trackId}
                    onClick={() => setSelectedTrackId(t.trackId)}
                    className={`cursor-pointer transition-colors ${
                      selectedTrackId === t.trackId
                        ? 'bg-cyan-950/40 border-l-2 border-cyan-400'
                        : 'hover:bg-naval-850/60'
                    }`}
                  >
                    <td className="py-2 px-2 font-bold text-cyan-tactical">{t.trackId}</td>
                    <td className="py-2 px-2 text-white font-sans">{t.classification}</td>
                    <td className="py-2 px-2">{t.rangeM.toFixed(1)}</td>
                    <td className="py-2 px-2">{t.bearingDeg > 0 ? '+' : ''}{t.bearingDeg.toFixed(1)}°</td>
                    <td className="py-2 px-2">{t.estSpeedMps.toFixed(2)} m/s</td>
                    <td className="py-2 px-2 text-amber-300 font-bold">{t.cpaM.toFixed(1)}</td>
                    <td className="py-2 px-2 text-cyan-tactical">{t.tcpaS > 0 ? `${t.tcpaS}s` : '—'}</td>
                    <td className="py-2 px-2">
                      <span className="px-1.5 py-0.5 rounded text-[9px] font-bold bg-naval-950 border border-naval-750 text-slate-300">
                        {t.status}
                      </span>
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

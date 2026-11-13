import React, { useState } from 'react';
import {
  Compass,
  Navigation,
  Activity,
  Layers,
  Sliders,
  CheckCircle2,
  RefreshCw,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const NavigationTelemetryPage: React.FC = () => {
  const { navigation } = useTelemetry();

  // DVL 4 Janus beams (30° angle to vertical)
  const dvlBeams = [
    { beam: 1, angle: '30° Fwd-Port', velocityMps: 0.72, valid: true },
    { beam: 2, angle: '30° Fwd-Stbd', velocityMps: 0.70, valid: true },
    { beam: 3, angle: '30° Aft-Port', velocityMps: 0.71, valid: true },
    { beam: 4, angle: '30° Aft-Stbd', velocityMps: 0.73, valid: true },
  ];

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Compass className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              16 · 6-DOF NAVIGATION KINEMATICS & AHRS TELEMETRY
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-cyan-950 border border-cyan-500/80 text-cyan-300">
              EKF SENSOR FUSION ACTIVE
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            VectorNav VN-100 (EKF attitude state) + Water Linked DVL A50 (Bottom track velocities)
          </p>
        </div>

        <div className="font-mono text-xs text-right">
          <div className="text-slate-400 text-[10px]">ODOMETRY DRIFT 1σ</div>
          <div className="text-base font-bold text-amber-400">±{navigation.uncertainty1Sigma.toFixed(1)} m</div>
        </div>
      </div>

      {/* Main Grid: Attitude Artificial Horizon (Left) + 6-DOF Kinematic Vectors (Right) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Attitude Gyro Screen */}
        <div className="lg:col-span-6 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">ARTIFICIAL HORIZON ATTITUDE INDICATOR</span>
            <span className="text-[10px] text-cyan-tactical font-bold">VN-100 SPI 200 Hz</span>
          </div>

          {/* Artificial Horizon Graphic */}
          <div className="relative w-full h-64 bg-slate-950 rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            {/* Sky / Sea split with rotation and pitch */}
            <div
              className="absolute inset-0 transition-transform duration-100"
              style={{
                transform: `rotate(${-navigation.roll}deg) translateY(${navigation.pitch * 3}px)`,
              }}
            >
              <div className="w-full h-1/2 bg-sky-900/60" />
              <div className="w-full h-1/2 bg-amber-950/70 border-t border-cyan-400" />
            </div>

            {/* Fixed reticle */}
            <div className="relative z-10 w-24 h-24 border-2 border-white/60 rounded-full flex items-center justify-center">
              <div className="w-8 h-0.5 bg-cyan-400" />
              <div className="w-0.5 h-8 bg-cyan-400" />
            </div>

            {/* Roll bank scale on top */}
            <div className="absolute top-2 text-[10px] text-white font-bold bg-black/60 px-2 py-0.5 rounded">
              ROLL: {navigation.roll.toFixed(1)}°
            </div>

            {/* Pitch scale on left */}
            <div className="absolute left-2 text-[10px] text-white font-bold bg-black/60 px-2 py-0.5 rounded">
              PITCH: {navigation.pitch.toFixed(1)}°
            </div>

            {/* Heading readout on bottom */}
            <div className="absolute bottom-2 text-xs text-cyan-tactical font-bold bg-black/70 px-3 py-1 rounded border border-cyan-800">
              HEADING: {navigation.heading.toFixed(1)}° TRUE
            </div>
          </div>

          <div className="grid grid-cols-3 gap-2 text-[11px] pt-1">
            <div className="bg-naval-950 p-2 rounded border border-naval-800 text-center">
              <div className="text-slate-400 text-[10px]">ROLL ANGLE</div>
              <div className="text-sm font-bold text-white mt-0.5">{navigation.roll.toFixed(1)}°</div>
            </div>
            <div className="bg-naval-950 p-2 rounded border border-naval-800 text-center">
              <div className="text-slate-400 text-[10px]">PITCH ANGLE</div>
              <div className="text-sm font-bold text-white mt-0.5">{navigation.pitch.toFixed(1)}°</div>
            </div>
            <div className="bg-naval-950 p-2 rounded border border-naval-800 text-center">
              <div className="text-slate-400 text-[10px]">YAW (HEADING)</div>
              <div className="text-sm font-bold text-cyan-tactical mt-0.5">{navigation.heading.toFixed(1)}°</div>
            </div>
          </div>
        </div>

        {/* 6-DOF Velocity & DVL Acoustic Beams (Right 50%) */}
        <div className="lg:col-span-6 space-y-4">
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
              LINEAR & ANGULAR VELOCITY VECTORS
            </h3>

            <div className="grid grid-cols-3 gap-2 text-[11px]">
              <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">SURGE VELOCITY (u)</div>
                <div className="text-base font-bold text-cyan-tactical mt-0.5">{navigation.speed.toFixed(2)} m/s</div>
                <div className="text-[9px] text-slate-500">Forward axis</div>
              </div>
              <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">SWAY VELOCITY (v)</div>
                <div className="text-base font-bold text-white mt-0.5">0.02 m/s</div>
                <div className="text-[9px] text-slate-500">Cross-track drift</div>
              </div>
              <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">HEAVE VELOCITY (w)</div>
                <div className="text-base font-bold text-purple-300 mt-0.5">-0.01 m/s</div>
                <div className="text-[9px] text-slate-500">Vertical axis</div>
              </div>
            </div>
          </div>

          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">DVL 4-BEAM ACOUSTIC VELOCITIES</span>
              <span className="text-[10px] text-emerald-400 font-bold">BOTTOM LOCK: 4/4 BEAMS</span>
            </div>

            <div className="grid grid-cols-2 gap-2 text-[11px]">
              {dvlBeams.map((b) => (
                <div key={b.beam} className="bg-naval-950 p-2.5 rounded border border-naval-800 flex justify-between items-center">
                  <div>
                    <div className="font-bold text-white">Beam {b.beam}</div>
                    <div className="text-[9px] text-slate-400">{b.angle}</div>
                  </div>
                  <div className="text-right">
                    <div className="text-xs font-bold text-cyan-tactical">{b.velocityMps.toFixed(2)} m/s</div>
                    <div className="text-[9px] text-emerald-400">VALID</div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

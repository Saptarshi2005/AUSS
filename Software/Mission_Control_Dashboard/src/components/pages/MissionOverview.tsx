import React, { useState } from 'react';
import {
  Layers,
  BatteryMedium,
  Radio,
  Compass,
  Cpu,
  ShieldCheck,
  ShieldAlert,
  Play,
  Pause,
  AlertTriangle,
  Clock,
  ArrowRight,
  Target,
  Maximize2,
  CheckCircle2,
  Navigation,
  Eye,
  Info,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { TacticalMap } from '../common/TacticalMap';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';
import { PageId } from '../layout/Sidebar';
import { ref1Img } from '../../assets/images';

interface MissionOverviewProps {
  onNavigate: (page: PageId) => void;
}

export const MissionOverview: React.FC<MissionOverviewProps> = ({ onNavigate }) => {
  const {
    navigation,
    power,
    communication,
    healthGrid,
    missionPlan,
    missionProgress,
    events,
    threats,
    telemetryHistory,
    operatingMode,
    failsafeState,
    currentTimeS,
    totalDurationS,
    reviewThreat,
    acknowledgeEvent,
  } = useTelemetry();

  const [contactReviewMsg, setContactReviewMsg] = useState<string | null>(null);

  // Time format helper
  const formatTime = (secs: number) => {
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    const s = Math.floor(secs % 60);
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  };

  // Find latest contact matching screenshot
  const latestContact = threats.find((t) => t.id === 'DET-NO-005') || threats[0] || {
    id: 'DET-NO-005',
    category: 'diver (unvalidated)',
    confidencePct: 82.0,
    estimatedRangeM: 26.8,
    bearingDeg: -20.2,
    reviewStatus: 'UNVERIFIED',
    sensorSource: 'FLS',
  };

  const handleReviewAction = (status: 'CONFIRMED_HOSTILE' | 'CONFIRMED_NEUTRAL' | 'FALSE_POSITIVE') => {
    reviewThreat(latestContact.id, status, 'Duty Operator');
    setContactReviewMsg(`Contact ${latestContact.id} marked as ${status.replace('_', ' ')}`);
    setTimeout(() => setContactReviewMsg(null), 4000);
  };

  const failsafeSteps = [
    { key: 'NOMINAL', label: 'NOMINAL' },
    { key: 'LOW_BATT_ASCENT', label: 'LOW_BATT_ASCENT' },
    { key: 'SATCOM_TX', label: 'SATCOM_TX' },
    { key: 'AWAIT_ACK', label: 'AWAIT_ACK' },
    { key: 'DOCK_TRANSIT', label: 'DOCK_TRANSIT' },
    { key: 'CHARGING', label: 'CHARGING' },
  ];

  return (
    <div className="space-y-4 font-sans select-none pb-8 text-slate-100">
      {/* 01 · OPERATIONS BREADCRUMB & DYNAMIC SUMMARY HEADER (Exact match to Screenshot 2 & 3) */}
      <div className="space-y-1">
        <div className="text-[11px] font-mono tracking-widest text-cyan-tactical uppercase font-bold">
          01 · OPERATIONS
        </div>
        <h2 className="text-base lg:text-lg font-mono font-bold text-white tracking-wide">
          Mission overview <span className="text-slate-300 font-normal">AUSS-01 is </span>
          <span className="text-emerald-400 font-bold">AUTONOMOUS</span>
          <span className="text-slate-300 font-normal"> at </span>
          <span className="text-white font-bold">{navigation.depthM.toFixed(1)} m</span>
          <span className="text-slate-300 font-normal">, SOC </span>
          <span className="text-white font-bold">{power.socPct.toFixed(1)} %</span>
          <span className="text-slate-300 font-normal">, failsafe </span>
          <span className="text-emerald-400 font-bold">{failsafeState.replace('ST_', '')}</span>
          <span className="text-slate-300 font-normal">. </span>
          <span className="text-emerald-400 font-normal">No warning or critical alerts active. </span>
          <span className="text-slate-400 font-normal text-xs">Replay T+{formatTime(currentTimeS)} (simulated).</span>
        </h2>
      </div>

      {/* PROMINENT DEFENSE SIMULATION DISCLAIMER BANNER (Exact match to Screenshot 2 & 3) */}
      <div className="bg-naval-900 border border-purple-500/40 rounded p-3 flex items-start space-x-3 text-xs shadow-md">
        <span className="px-1.5 py-0.5 rounded bg-purple-900/60 border border-purple-400/80 text-purple-300 font-mono font-bold text-[10px] tracking-wider flex-shrink-0">
          SIMULATED
        </span>
        <p className="text-slate-300 text-[11px] leading-relaxed">
          Every value on this console is replayed from a synthetic dataset generated from the handbook architecture and BOM design figures. 
          No vehicle, sensor or network is connected. Underwater positions are EKF dead-reckoned estimates in a local frame; no geographic coordinates are claimed.
        </p>
      </div>

      {/* TOP 4 HIGH-VISIBILITY OPERATIONAL STATUS CARDS (Screenshot 3 match) */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 font-mono">
        {/* CARD 1: VEHICLE STATUS */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2.5 shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-[10px] text-slate-400 uppercase tracking-widest font-semibold">VEHICLE STATUS</span>
            <span className="text-[9px] text-purple-400 bg-purple-950/60 px-1 rounded border border-purple-500/40">SIMULATED</span>
          </div>

          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2">
              <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse" />
              <span className="text-white font-bold text-sm">ONLINE</span>
            </div>
            <span className="px-2 py-0.5 rounded border border-emerald-400/80 bg-emerald-950/40 text-emerald-400 text-xs font-bold uppercase">
              AUTONOMOUS
            </span>
          </div>

          <div className="grid grid-cols-2 gap-2 text-xs pt-1">
            <div>
              <span className="text-[10px] text-slate-400 block">ELAPSED</span>
              <span className="text-white font-bold">{formatTime(currentTimeS)}</span>
              <span className="text-[9px] text-slate-400 block">mission time (sim)</span>
            </div>
            <div>
              <span className="text-[10px] text-slate-400 block">FAILSAFE</span>
              <span className="text-emerald-400 font-bold">{failsafeState.replace('ST_', '')}</span>
              <span className="text-[9px] text-slate-400 block">state machine idle</span>
            </div>
          </div>

          <div className="space-y-1 pt-1 border-t border-naval-750">
            <div className="flex justify-between text-[10px]">
              <span className="text-slate-400">Mission progress</span>
              <span className="text-cyan-tactical font-bold">{missionProgress.progressPercentage.toFixed(0)} % of 112 min plan</span>
            </div>
            <div className="w-full bg-naval-950 rounded-full h-1.5 overflow-hidden">
              <div 
                className="bg-cyan-tactical h-full rounded-full transition-all duration-300"
                style={{ width: `${missionProgress.progressPercentage}%` }}
              />
            </div>
            <span className="text-[10px] text-slate-400 block pt-0.5">
              Phase: <span className="text-slate-200">{missionProgress.phase}</span>
            </span>
          </div>
        </div>

        {/* CARD 2: NAVIGATION */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2.5 shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-[10px] text-slate-400 uppercase tracking-widest font-semibold">NAVIGATION</span>
            <span className="text-[9px] text-cyan-400 bg-cyan-950/60 px-1 rounded border border-cyan-500/40">ESTIMATED</span>
          </div>

          <div className="grid grid-cols-2 gap-2">
            <div>
              <span className="text-[10px] text-slate-400 block">DEPTH</span>
              <div className="flex items-baseline space-x-1">
                <span className="text-lg font-bold text-white">{navigation.depthM.toFixed(1)}</span>
                <span className="text-slate-400 text-xs">m</span>
              </div>
              <span className="text-[9px] text-slate-400">Bar30</span>
            </div>
            <div>
              <span className="text-[10px] text-slate-400 block">SPEED</span>
              <div className="flex items-baseline space-x-1">
                <span className="text-lg font-bold text-white">{navigation.speedMps.toFixed(2)}</span>
                <span className="text-slate-400 text-xs">m/s</span>
              </div>
              <span className="text-[9px] text-slate-400">DVL</span>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2 text-xs pt-1">
            <div>
              <span className="text-[10px] text-slate-400 block">HEADING</span>
              <span className="text-white font-bold">{navigation.headingDeg.toFixed(0)} °</span>
              <span className="text-[9px] text-slate-400 block">VN-100</span>
            </div>
            <div>
              <span className="text-[10px] text-slate-400 block">PITCH / ROLL</span>
              <span className="text-white font-bold">{navigation.pitchDeg.toFixed(1)} / {navigation.rollDeg.toFixed(1)} °</span>
            </div>
          </div>

          <div className="pt-1 border-t border-naval-750 space-y-0.5 text-[10px]">
            <div className="flex justify-between">
              <span className="text-slate-400">Position (odom)</span>
              <span className="text-white font-bold">{navigation.xM.toFixed(1)} E, {navigation.yM.toFixed(1)} N m</span>
            </div>
            <div className="flex justify-between text-slate-400">
              <span>Lat / lon</span>
              <span className="italic">n/a - no geodetic ref.</span>
            </div>
            <div className="flex justify-between pt-0.5">
              <span className="text-slate-400">Uncertainty 1σ</span>
              <span className="text-amber-400 font-bold">±{navigation.uncertainty1SigmaM.toFixed(1)} m · DEGRADING</span>
            </div>
          </div>
        </div>

        {/* CARD 3: POWER */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2.5 shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-[10px] text-slate-400 uppercase tracking-widest font-semibold">POWER</span>
            <span className="text-[9px] text-purple-400 bg-purple-950/60 px-1 rounded border border-purple-500/40">SIMULATED</span>
          </div>

          <div>
            <div className="flex justify-between items-baseline mb-1">
              <span className="text-[10px] text-slate-400">STATE OF CHARGE</span>
              <span className="text-[9px] px-1.5 py-0.2 rounded bg-naval-800 text-slate-300 border border-naval-700">DISCHARGING</span>
            </div>
            <div className="flex items-baseline space-x-1.5">
              <span className="text-2xl font-bold text-white">{power.socPct.toFixed(1)}</span>
              <span className="text-cyan-tactical font-bold text-sm">%</span>
            </div>
            <div className="w-full bg-naval-950 rounded-full h-1.5 mt-1 overflow-hidden">
              <div 
                className="bg-emerald-400 h-full rounded-full transition-all duration-300"
                style={{ width: `${power.socPct}%` }}
              />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2 text-xs pt-1">
            <div>
              <span className="text-[10px] text-slate-400 block">VOLTAGE</span>
              <span className="text-white font-bold">{power.packVoltageV.toFixed(2)} V</span>
            </div>
            <div>
              <span className="text-[10px] text-slate-400 block">CURRENT</span>
              <span className="text-white font-bold">{power.packCurrentA.toFixed(2)} A</span>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-2 text-xs pt-1 border-t border-naval-750">
            <div>
              <span className="text-[10px] text-slate-400 block">POWER</span>
              <span className="text-white font-bold">{power.powerW.toFixed(1)} W</span>
            </div>
            <div>
              <span className="text-[10px] text-slate-400 block">ENDURANCE</span>
              <span className="text-white font-bold">{power.estimatedEnduranceHours.toFixed(1)} h</span>
              <span className="text-[8px] text-slate-400 block">to 20% reserve · provisional</span>
            </div>
          </div>

          <p className="text-[9px] text-slate-400 italic pt-0.5">
            Battery temperature: not instrumented (no sensor in handbook/BOM).
          </p>
        </div>

        {/* CARD 4: SURVEILLANCE */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-[10px] text-slate-400 uppercase tracking-widest font-semibold">SURVEILLANCE</span>
            <span className="text-[9px] text-purple-400 bg-purple-950/60 px-1 rounded border border-purple-500/40">SIMULATED</span>
          </div>

          <div className="space-y-1 text-xs">
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">Sonar (FLS)</span>
              <span className="px-1.5 py-0.2 rounded bg-emerald-950/80 border border-emerald-500/60 text-emerald-400 text-[9px] font-bold">SIM OK</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">Optical camera</span>
              <span className="px-1.5 py-0.2 rounded bg-cyan-950/80 border border-cyan-500/60 text-cyan-400 text-[9px] font-bold">SIM FEED</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">Thermal camera</span>
              <span className="px-1.5 py-0.2 rounded bg-purple-950/80 border border-purple-500/60 text-purple-300 text-[9px] font-bold">PROPOSED</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">DVL</span>
              <span className="px-1.5 py-0.2 rounded bg-emerald-950/80 border border-emerald-500/60 text-emerald-400 text-[9px] font-bold">BOTTOM LOCK</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">IMU</span>
              <span className="px-1.5 py-0.2 rounded bg-emerald-950/80 border border-emerald-500/60 text-emerald-400 text-[9px] font-bold">SIM OK</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">Pressure / depth</span>
              <span className="px-1.5 py-0.2 rounded bg-emerald-950/80 border border-emerald-500/60 text-emerald-400 text-[9px] font-bold">SIM OK</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-slate-300 text-[11px]">Communications</span>
              <span className="px-1.5 py-0.2 rounded bg-emerald-950/80 border border-emerald-500/60 text-emerald-400 text-[9px] font-bold">ACOUSTIC UP</span>
            </div>
            <div className="flex justify-between items-center pt-1 border-t border-naval-750">
              <span className="text-slate-300 text-[11px]">Threat detection</span>
              <span className="px-1.5 py-0.2 rounded bg-amber-500/20 border border-amber-500/80 text-amber-300 text-[9px] font-bold">4 UNVERIFIED</span>
            </div>
          </div>
        </div>
      </div>

      {/* SECOND ROW: TACTICAL POSITION, MISSION & FAILSAFE, LATEST CONTACT */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-3">
        {/* PANEL 1: TACTICAL POSITION [EKF ESTIMATE] (Screenshot 2 Match) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 flex flex-col justify-between shadow-md font-mono">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5 mb-2">
            <span className="text-xs font-bold text-white tracking-wider">TACTICAL POSITION</span>
            <span className="text-[10px] px-1.5 py-0.5 rounded border border-cyan-500/60 bg-cyan-950/40 text-cyan-tactical font-bold">
              EKF ESTIMATE
            </span>
          </div>

          {/* Lawnmower Canvas Visualization */}
          <div className="relative w-full h-[220px] bg-naval-950 rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            {/* Grid background */}
            <div className="absolute inset-0 naval-grid opacity-60" />

            {/* Basin Geofence Polygon */}
            <div className="absolute inset-4 border border-dashed border-red-500/40 rounded-sm" />

            {/* SVG Lawnmower Route & Submarine Vector */}
            <svg className="w-full h-full p-4" viewBox="0 0 600 360">
              {/* Planned route lines */}
              <polyline
                points="80,60 550,60 580,105 100,105 80,150 550,150 580,195 100,195 80,240 550,240 580,285 100,285"
                fill="none"
                stroke="#00f0ff"
                strokeWidth="2.5"
                strokeDasharray="6 4"
                className="opacity-70"
              />

              {/* Waypoint circle nodes */}
              {[
                [80,60], [550,60], [580,105], [100,105], [80,150], [550,150], [580,195], [100,195], [80,240]
              ].map(([x, y], idx) => (
                <circle key={idx} cx={x} cy={y} r="4" fill="#090e1c" stroke="#00f0ff" strokeWidth="1.5" />
              ))}

              {/* Contact cross markers (matching screenshot pink crosses) */}
              <g transform="translate(180, 150)">
                <line x1="-5" y1="-5" x2="5" y2="5" stroke="#f43f5e" strokeWidth="2" />
                <line x1="5" y1="-5" x2="-5" y2="5" stroke="#f43f5e" strokeWidth="2" />
              </g>
              <g transform="translate(260, 200)">
                <line x1="-5" y1="-5" x2="5" y2="5" stroke="#f43f5e" strokeWidth="2" />
                <line x1="5" y1="-5" x2="-5" y2="5" stroke="#f43f5e" strokeWidth="2" />
              </g>

              {/* Submarine Heading Arrow & Position */}
              <g transform={`translate(${Math.min(560, Math.max(80, navigation.xM))}, ${Math.min(320, Math.max(60, navigation.yM))}) rotate(${navigation.headingDeg})`}>
                <polygon points="0,-12 8,8 0,4 -8,8" fill="#ffffff" stroke="#00f0ff" strokeWidth="1.5" />
                <circle cx="0" cy="0" r="14" fill="none" stroke="#00f0ff" strokeWidth="1" strokeDasharray="3 3" opacity="0.6" />
              </g>
            </svg>

            {/* Coordinates Badge */}
            <div className="absolute bottom-2 left-2 px-2 py-0.5 rounded bg-naval-900/90 border border-naval-700 text-[10px] text-cyan-300">
              X: {navigation.xM.toFixed(1)}m · Y: {navigation.yM.toFixed(1)}m · {navigation.headingDeg.toFixed(0)}°
            </div>
          </div>

          <div className="text-[10px] text-slate-400 mt-2">
            Local odometry frame (metres from launch origin). Simulated basin — no geographic reference configured.
          </div>
        </div>

        {/* PANEL 2: MISSION & FAILSAFE (Screenshot 2 Match) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 flex flex-col justify-between shadow-md font-mono">
          <div>
            <div className="flex justify-between items-center border-b border-naval-750 pb-1.5 mb-2">
              <span className="text-xs font-bold text-white tracking-wider">MISSION & FAILSAFE</span>
              <span className="text-[9px] text-purple-400 bg-purple-950/60 px-1.5 py-0.2 rounded border border-purple-500/40">
                SIMULATED
              </span>
            </div>

            <h3 className="text-sm font-bold text-white mb-1">
              Harbour survey patrol — nominal
            </h3>
            <p className="text-[11px] text-slate-400 leading-relaxed mb-3">
              Lawnmower FLS survey of the simulated basin at 12–14 m, return to recovery point, surface GNSS fix and drift discharge (§5.3).
            </p>

            <div className="grid grid-cols-2 gap-y-1.5 text-xs mb-4">
              <div className="flex justify-between pr-2">
                <span className="text-slate-400 text-[11px]">Mission ID</span>
                <span className="text-cyan-tactical font-bold">AUSS-SIM-001</span>
              </div>
              <div className="flex justify-between pl-2">
                <span className="text-slate-400 text-[11px]">Waypoint</span>
                <span className="text-white font-bold">WP12 of 16</span>
              </div>
              <div className="flex justify-between pr-2">
                <span className="text-slate-400 text-[11px]">Target depth</span>
                <span className="text-white font-bold">14 m</span>
              </div>
              <div className="flex justify-between pl-2">
                <span className="text-slate-400 text-[11px]">SATCOM</span>
                <span className="text-slate-400 text-[10px]">no session (surface-only)</span>
              </div>
            </div>
          </div>

          {/* Interactive Low-Battery Failsafe State Machine (Handbook §4.7) */}
          <div className="space-y-1.5 pt-2 border-t border-naval-750">
            <span className="text-[10px] text-slate-400 block font-semibold uppercase">
              Low-battery failsafe state (§4.7)
            </span>
            <div className="flex flex-wrap items-center gap-1.5 text-[10px]">
              {failsafeSteps.map((step, idx) => {
                const isCurrent = failsafeState.includes(step.key);
                return (
                  <React.Fragment key={step.key}>
                    <span
                      className={`px-2 py-1 rounded border font-bold transition-all ${
                        isCurrent
                          ? 'bg-amber-500 text-black border-amber-400 shadow-[0_0_10px_rgba(245,158,11,0.4)]'
                          : 'bg-naval-950 border-naval-750 text-slate-400'
                      }`}
                    >
                      {step.label}
                    </span>
                    {idx < failsafeSteps.length - 1 && (
                      <span className="text-slate-400">→</span>
                    )}
                  </React.Fragment>
                );
              })}
            </div>
          </div>
        </div>

        {/* PANEL 3: LATEST CONTACT (Screenshot 2 Match) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 flex flex-col justify-between shadow-md font-mono">
          <div>
            <div className="flex justify-between items-center border-b border-naval-750 pb-1.5 mb-2">
              <span className="text-xs font-bold text-white tracking-wider">LATEST CONTACT</span>
              <span className={`text-[10px] px-1.5 py-0.5 rounded border font-bold ${
                latestContact.reviewStatus === 'UNVERIFIED'
                  ? 'border-amber-500/80 bg-amber-950/40 text-amber-300'
                  : latestContact.reviewStatus === 'CONFIRMED_HOSTILE'
                  ? 'border-red-500 bg-red-950 text-red-200'
                  : 'border-emerald-500 bg-emerald-950 text-emerald-200'
              }`}>
                {latestContact.reviewStatus}
              </span>
            </div>

            {/* Bounding box image & classification metadata */}
            <div className="flex space-x-3 mb-2">
              <div className="relative w-28 h-24 bg-naval-950 rounded border border-naval-800 overflow-hidden flex-shrink-0 flex items-center justify-center">
                <img
                  src={ref1Img}
                  alt="Acoustic Sonar Contact"
                  className="w-full h-full object-cover filter brightness-75 contrast-125"
                />
                <div className="absolute inset-2 border-2 border-pink-500/90 rounded-sm shadow-[0_0_8px_rgba(244,63,94,0.5)]" />
              </div>

              <div className="space-y-1 text-xs min-w-0">
                <span className="text-white font-bold text-[13px] block truncate">
                  POSSIBLE CONTACT
                </span>
                <span className="text-slate-400 text-[10px] block">
                  {latestContact.id} · {latestContact.sensorSource} · T+{formatTime(currentTimeS - 50)}
                </span>
                <span className="text-[11px] block">
                  Model class: <b className="text-cyan-300">{latestContact.category}</b>
                </span>
                <span className="text-[11px] block">
                  Model confidence: <b className="text-white">{(latestContact.confidencePct / 100).toFixed(2)}</b>
                </span>
                <span className="text-[10px] text-slate-300 block">
                  Range {latestContact.estimatedRangeM || 26.8} m · bearing {latestContact.bearingDeg || -20.2}° rel.
                </span>
                <span className="inline-block px-1.5 py-0.2 rounded bg-red-950 border border-red-500/80 text-red-300 font-bold text-[9px] uppercase">
                  PRIORITY HIGH
                </span>
              </div>
            </div>

            {/* Review actions buttons (Part 28 functional) */}
            <div className="grid grid-cols-3 gap-1 pt-2 border-t border-naval-750 text-[10px]">
              <button
                onClick={() => handleReviewAction('CONFIRMED_HOSTILE')}
                className="py-1 px-1 rounded bg-red-950/80 hover:bg-red-900 border border-red-500/80 text-red-300 font-bold transition-colors text-center"
              >
                Confirm Hostile
              </button>
              <button
                onClick={() => handleReviewAction('CONFIRMED_NEUTRAL')}
                className="py-1 px-1 rounded bg-emerald-950/80 hover:bg-emerald-900 border border-emerald-500/80 text-emerald-300 font-bold transition-colors text-center"
              >
                Confirm Neutral
              </button>
              <button
                onClick={() => handleReviewAction('FALSE_POSITIVE')}
                className="py-1 px-1 rounded bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-300 font-bold transition-colors text-center"
              >
                False Positive
              </button>
            </div>

            {contactReviewMsg && (
              <div className="text-[10px] text-cyan-300 font-mono mt-1 text-center animate-fade-in">
                {contactReviewMsg}
              </div>
            )}
          </div>

          <div className="text-[10px] text-slate-400 mt-2">
            Model confidence is not the probability that an object is dangerous.
          </div>
        </div>
      </div>

      {/* THIRD ROW: DEPTH & SOC GRAPH, SYSTEM HEALTH, RECENT LOGS */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-3">
        {/* GRAPH: DEPTH & STATE OF CHARGE (Screenshot 2 Match) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md font-mono">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-xs font-bold text-white tracking-wider">DEPTH & STATE OF CHARGE</span>
            <span className="text-[10px] text-slate-400">Last 30 min of replay</span>
          </div>

          <div className="flex items-center space-x-4 text-[10px]">
            <span className="flex items-center space-x-1">
              <span className="w-2.5 h-0.5 bg-cyan-400 inline-block" />
              <span className="text-cyan-300">Depth, m (left axis)</span>
            </span>
            <span className="flex items-center space-x-1">
              <span className="w-2.5 h-0.5 bg-emerald-400 inline-block" />
              <span className="text-emerald-300">SOC, % (right axis)</span>
            </span>
          </div>

          <div className="h-44 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={telemetryHistory.slice(-30)}>
                <XAxis dataKey="time" stroke="#475569" fontSize={9} tickLine={false} />
                <YAxis yAxisId="left" stroke="#22d3ee" fontSize={9} domain={[0, 20]} />
                <YAxis yAxisId="right" orientation="right" stroke="#10b981" fontSize={9} domain={[50, 100]} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#090e1c', borderColor: '#00f0ff', fontSize: '11px', borderRadius: '4px' }}
                />
                <Line yAxisId="left" type="monotone" dataKey="depth" stroke="#00f0ff" strokeWidth={2} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="battery" stroke="#10b981" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* SYSTEM HEALTH CHECKLIST (Screenshot 2 Match) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2.5 shadow-md font-mono">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-xs font-bold text-white tracking-wider">SYSTEM HEALTH</span>
            <button
              onClick={() => onNavigate('diagnostics')}
              className="text-[10px] text-cyan-tactical hover:underline"
            >
              Diagnostics →
            </button>
          </div>

          <div className="grid grid-cols-2 gap-2 text-xs">
            <div className="p-2 rounded bg-naval-950/80 border border-naval-800">
              <div className="flex items-center space-x-1.5 mb-1">
                <span className="w-2 h-2 rounded-full bg-emerald-400" />
                <span className="text-[10px] text-slate-300 truncate font-semibold">High-level compute</span>
              </div>
              <span className="text-white font-bold text-xs">58 °C</span>
              <span className="text-[9px] text-slate-400 block">Jetson Orin Nano</span>
            </div>

            <div className="p-2 rounded bg-naval-950/80 border border-naval-800">
              <div className="flex items-center space-x-1.5 mb-1">
                <span className="w-2 h-2 rounded-full bg-emerald-400" />
                <span className="text-[10px] text-slate-300 truncate font-semibold">Flight controller</span>
              </div>
              <span className="text-white font-bold text-xs">Heartbeat OK</span>
              <span className="text-[9px] text-slate-400 block">Teensy 4.1</span>
            </div>

            <div className="p-2 rounded bg-naval-950/80 border border-naval-800">
              <div className="flex items-center space-x-1.5 mb-1">
                <span className="w-2 h-2 rounded-full bg-emerald-400" />
                <span className="text-[10px] text-slate-300 truncate font-semibold">Inertial measurement</span>
              </div>
              <span className="text-white font-bold text-xs">Heartbeat OK</span>
              <span className="text-[9px] text-slate-400 block">VN-100</span>
            </div>

            <div className="p-2 rounded bg-naval-950/80 border border-naval-800">
              <div className="flex items-center space-x-1.5 mb-1">
                <span className="w-2 h-2 rounded-full bg-emerald-400" />
                <span className="text-[10px] text-slate-300 truncate font-semibold">Doppler velocity log</span>
              </div>
              <span className="text-emerald-400 font-bold text-xs">Bottom lock</span>
              <span className="text-[9px] text-slate-400 block">DVL-A50</span>
            </div>
          </div>

          <div className="p-2 rounded bg-naval-950/80 border border-naval-800 flex justify-between items-center text-xs">
            <span className="text-slate-300 text-[11px]">Optical leak probe 1 & 2</span>
            <span className="text-emerald-400 font-bold text-xs">DRY / NOMINAL</span>
          </div>
        </div>

        {/* RECENT LOGS & EVENTS FEED (Screenshot 2 Match) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md font-mono">
          <div className="flex justify-between items-center border-b border-naval-750 pb-1.5">
            <span className="text-xs font-bold text-white tracking-wider">RECENT LOGS & EVENTS</span>
            <button
              onClick={() => onNavigate('logging')}
              className="text-[10px] text-cyan-tactical hover:underline"
            >
              All logs →
            </button>
          </div>

          <div className="space-y-2 text-xs overflow-y-auto max-h-48 pr-1">
            <div className="p-2 rounded bg-naval-950/80 border border-naval-800 space-y-0.5">
              <div className="flex justify-between text-[10px]">
                <span className="text-slate-400 font-bold">T+01:06:13</span>
                <span className="px-1 rounded bg-blue-950 border border-blue-500/60 text-blue-300 font-bold text-[9px]">Comms</span>
              </div>
              <p className="text-slate-200 text-[11px] leading-tight">
                ACOUSTIC THREAT_FRAME RECEIVED (M64 64 bps)
              </p>
            </div>

            <div className="p-2 rounded bg-naval-950/80 border border-naval-800 space-y-0.5">
              <div className="flex justify-between text-[10px]">
                <span className="text-slate-400 font-bold">T+01:06:10</span>
                <span className="px-1 rounded bg-purple-950 border border-purple-500/60 text-purple-300 font-bold text-[9px]">Detection</span>
              </div>
              <p className="text-slate-200 text-[11px] leading-tight">
                DET-NO-005 FLS · model class diver · conf 0.82 · unverified
              </p>
            </div>

            <div className="p-2 rounded bg-naval-950/80 border border-naval-800 space-y-0.5">
              <div className="flex justify-between text-[10px]">
                <span className="text-slate-400 font-bold">T+01:06:10</span>
                <span className="px-1 rounded bg-amber-950 border border-amber-500/60 text-amber-300 font-bold text-[9px]">Alert</span>
              </div>
              <p className="text-slate-200 text-[11px] leading-tight">
                ALERT Contact requires operator review · DET-NO-005
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

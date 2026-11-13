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

interface CommandDashboardProps {
  onNavigate: (page: PageId) => void;
}

export const CommandDashboard: React.FC<CommandDashboardProps> = ({ onNavigate }) => {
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
    pauseMission,
    resumeMission,
    abortMission,
    acknowledgeEvent,
  } = useTelemetry();

  const [severityFilter, setSeverityFilter] = useState<'ALL' | 'CRITICAL' | 'WARNING'>('ALL');

  const filteredEvents = events.filter((e) => {
    if (severityFilter === 'ALL') return true;
    return e.severity === severityFilter;
  });

  const latestThreat = threats[0];

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* 1. TOP HIGH-VISIBILITY OPERATIONAL STATUS CARDS */}
      <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 xl:grid-cols-10 gap-2">
        {/* Card 1: Connection Status */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>LINK</span>
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-sm text-emerald-400 tracking-wide">
              {operatingMode === 'SIMULATION' ? 'SIM-ONLINE' : 'HARDWARE'}
            </div>
            <div className="text-[10px] text-slate-400 font-mono truncate">UDP micro-ROS</div>
          </div>
        </div>

        {/* Card 2: Mission Mode */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>MODE</span>
            <Radio className="w-3 h-3 text-cyan-400" />
          </div>
          <div className="mt-1">
            <div className={`font-mono font-bold text-xs truncate ${
              failsafeState !== 'ST_NOMINAL' ? 'text-red-400 animate-pulse' : 'text-cyan-tactical'
            }`}>
              {failsafeState !== 'ST_NOMINAL' ? failsafeState : missionPlan.state}
            </div>
            <div className="text-[10px] text-slate-400 font-mono truncate">{missionPlan.code}</div>
          </div>
        </div>

        {/* Card 3: Battery SOC */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>BATTERY</span>
            <BatteryMedium className={`w-3.5 h-3.5 ${power.socPct <= 20 ? 'text-red-500' : 'text-emerald-400'}`} />
          </div>
          <div className="mt-1">
            <div className={`font-mono font-bold text-base ${power.socPct <= 20 ? 'text-red-400 animate-pulse' : 'text-white'}`}>
              {power.socPct.toFixed(1)}%
            </div>
            <div className="text-[10px] text-slate-400 font-mono">{power.packVoltageV.toFixed(2)} V (4S)</div>
          </div>
        </div>

        {/* Card 4: Endurance Estimate */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>ENDURANCE</span>
            <Clock className="w-3 h-3 text-cyan-400" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-base text-white">
              {power.estimatedEnduranceHours.toFixed(1)} hrs
            </div>
            <div className="text-[10px] text-slate-400 font-mono">{power.powerDrawWatts.toFixed(0)} W Avg Load</div>
          </div>
        </div>

        {/* Card 5: Depth */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>DEPTH</span>
            <Layers className="w-3.5 h-3.5 text-cyan-tactical" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-base text-cyan-tactical">
              {navigation.depthM.toFixed(1)} m
            </div>
            <div className="text-[10px] text-slate-400 font-mono">Max: 100 m</div>
          </div>
        </div>

        {/* Card 6: Speed */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>SPEED</span>
            <Navigation className="w-3 h-3 text-cyan-400" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-base text-white">
              {navigation.speedMps.toFixed(1)} m/s
            </div>
            <div className="text-[10px] text-slate-400 font-mono">DVL Ground Track</div>
          </div>
        </div>

        {/* Card 7: Heading */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>HEADING</span>
            <Compass className="w-3.5 h-3.5 text-cyan-400" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-base text-white">
              {navigation.headingDeg.toFixed(0)}°
            </div>
            <div className="text-[10px] text-slate-400 font-mono">VN-100 AHRS</div>
          </div>
        </div>

        {/* Card 8: Position Fix */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>POS ACCURACY</span>
            <span className="w-2 h-2 rounded-full bg-cyan-400" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-sm text-cyan-300">
              ±{navigation.positionUncertaintyRadiusM.toFixed(1)} m
            </div>
            <div className="text-[10px] text-slate-400 font-mono">{navigation.positionSource}</div>
          </div>
        </div>

        {/* Card 9: Comms Status */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>COMMS</span>
            <Radio className="w-3 h-3 text-emerald-400" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-xs text-emerald-400 truncate">
              {communication.acousticModemStatus}
            </div>
            <div className="text-[10px] text-slate-400 font-mono">Acoustic 64 bps</div>
          </div>
        </div>

        {/* Card 10: Overall Health */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-2.5 flex flex-col justify-between shadow-sm">
          <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
            <span>HEALTH</span>
            <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
          </div>
          <div className="mt-1">
            <div className="font-mono font-bold text-xs text-emerald-400">
              ALL NOMINAL
            </div>
            <div className="text-[10px] text-slate-400 font-mono">10/10 OK</div>
          </div>
        </div>
      </div>

      {/* 2. MAIN OPERATIONAL GRID */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Left Column (8 cols): Live Map + Telemetry History Charts */}
        <div className="lg:col-span-8 space-y-4">
          {/* Tactical Map Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center space-x-2">
                <span className="w-2 h-2 rounded-full bg-cyan-tactical animate-pulse" />
                <h3 className="font-mono font-bold text-xs tracking-wider text-white">LIVE NAVIGATION OVERVIEW</h3>
                <span className="text-[10px] font-mono text-slate-400 bg-naval-800 px-1.5 py-0.5 rounded border border-naval-700">
                  Bay of Bengal Sector 4
                </span>
              </div>
              <button
                onClick={() => onNavigate('map')}
                className="text-[11px] font-mono text-cyan-tactical hover:text-white flex items-center space-x-1"
              >
                <span>EXPAND WORKSPACE</span>
                <ArrowRight className="w-3 h-3" />
              </button>
            </div>

            <div className="h-80 w-full">
              <TacticalMap height="100%" interactive={true} />
            </div>
          </div>

          {/* Telemetry Graphs Card (Replicating Ref Image 1 Panel 4) */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center space-x-2">
                <h3 className="font-mono font-bold text-xs tracking-wider text-white">TELEMETRY TRENDS</h3>
                <span className="text-[10px] font-mono text-slate-400">(Last 90 Minutes)</span>
              </div>
              <div className="flex items-center space-x-3 text-[10px] font-mono">
                <span className="flex items-center space-x-1"><span className="w-2.5 h-0.5 bg-cyan-400" /><span>Depth (m)</span></span>
                <span className="flex items-center space-x-1"><span className="w-2.5 h-0.5 bg-emerald-400" /><span>Battery (%)</span></span>
                <span className="flex items-center space-x-1"><span className="w-2.5 h-0.5 bg-amber-400" /><span>Speed (m/s)</span></span>
                <span className="flex items-center space-x-1"><span className="w-2.5 h-0.5 bg-purple-400" /><span>Temp (°C)</span></span>
              </div>
            </div>

            <div className="h-44 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={telemetryHistory}>
                  <XAxis dataKey="time" stroke="#475569" fontSize={10} tickLine={false} />
                  <YAxis stroke="#475569" fontSize={10} tickLine={false} domain={[0, 100]} />
                  <Tooltip
                    contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e3056', fontSize: '11px', fontFamily: 'monospace' }}
                  />
                  <Line type="monotone" dataKey="depth" stroke="#00f0ff" strokeWidth={1.8} dot={false} />
                  <Line type="monotone" dataKey="battery" stroke="#10b981" strokeWidth={1.8} dot={false} />
                  <Line type="monotone" dataKey="speed" stroke="#f59e0b" strokeWidth={1.5} dot={false} />
                  <Line type="monotone" dataKey="temperature" stroke="#c084fc" strokeWidth={1.2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        {/* Right Column (4 cols): Mission Overview, AI Threat, System Health */}
        <div className="lg:col-span-4 space-y-4">
          {/* Mission Overview Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2 pb-1.5 border-b border-naval-750">
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">MISSION OVERVIEW</h3>
              <span className="px-1.5 py-0.5 rounded text-[10px] font-mono bg-cyan-950 text-cyan-300 border border-cyan-800">
                {missionPlan.code}
              </span>
            </div>

            <div className="space-y-2 text-xs">
              <div className="font-medium text-slate-200 text-[11px] leading-tight">
                {missionPlan.name}
              </div>

              {/* Progress Bar */}
              <div>
                <div className="flex justify-between text-[11px] font-mono mb-1">
                  <span className="text-slate-400">Waypoint Progress:</span>
                  <span className="font-bold text-cyan-tactical">{missionProgress.percentComplete}%</span>
                </div>
                <div className="w-full bg-naval-950 rounded-full h-2 border border-naval-700 overflow-hidden">
                  <div
                    className="bg-cyan-tactical h-full rounded-full transition-all duration-500 shadow-tactical-cyan"
                    style={{ width: `${missionProgress.percentComplete}%` }}
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-2 font-mono text-[11px] pt-1 text-slate-300">
                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">TIME ELAPSED</div>
                  <div className="font-bold text-white text-xs mt-0.5">
                    {Math.floor((missionProgress.elapsedTimeSec ?? 4020) / 3600).toString().padStart(2, '0')}:
                    {Math.floor(((missionProgress.elapsedTimeSec ?? 4020) % 3600) / 60).toString().padStart(2, '0')}:
                    {((missionProgress.elapsedTimeSec ?? 4020) % 60).toString().padStart(2, '0')}
                  </div>
                </div>
                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">EST. COMPLETION</div>
                  <div className="font-bold text-white text-xs mt-0.5">
                    {Math.floor(missionPlan.estimatedDurationSec / 3600).toString().padStart(2, '0')}:
                    {Math.floor((missionPlan.estimatedDurationSec % 3600) / 60).toString().padStart(2, '0')}:00
                  </div>
                </div>
              </div>

              {/* Pause & Abort Controls */}
              <div className="flex space-x-2 pt-2">
                {missionPlan.state === 'EXECUTING' ? (
                  <button
                    onClick={pauseMission}
                    className="flex-1 py-1.5 rounded bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 border border-amber-500/40 font-mono font-semibold text-xs flex items-center justify-center space-x-1.5 transition-colors"
                  >
                    <Pause className="w-3.5 h-3.5" />
                    <span>PAUSE</span>
                  </button>
                ) : (
                  <button
                    onClick={resumeMission}
                    className="flex-1 py-1.5 rounded bg-emerald-500/20 hover:bg-emerald-500/30 text-emerald-300 border border-emerald-500/40 font-mono font-semibold text-xs flex items-center justify-center space-x-1.5 transition-colors"
                  >
                    <Play className="w-3.5 h-3.5" />
                    <span>RESUME</span>
                  </button>
                )}

                <button
                  onClick={abortMission}
                  className="flex-1 py-1.5 rounded bg-red-500/20 hover:bg-red-500/30 text-red-300 border border-red-500/40 font-mono font-semibold text-xs flex items-center justify-center space-x-1.5 transition-colors"
                >
                  <AlertTriangle className="w-3.5 h-3.5" />
                  <span>ABORT</span>
                </button>
              </div>
            </div>
          </div>

          {/* AI Threat Detection Card (Matching Ref Image 1 Panel 4) */}
          <div className="bg-naval-900 border border-red-500/40 rounded-lg p-3 shadow-tactical-red relative overflow-hidden">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center space-x-2">
                <Target className="w-4 h-4 text-red-400 animate-pulse" />
                <h3 className="font-mono font-bold text-xs tracking-wider text-red-200">AI THREAT DETECTION</h3>
              </div>
              <span className="px-1.5 py-0.2 rounded text-[9px] font-mono font-bold bg-red-600 text-white">
                HIGH PRIORITY
              </span>
            </div>

            {latestThreat && (
              <div className="space-y-2 text-xs">
                {/* Sonar Canvas Simulation */}
                <div className="relative h-28 w-full bg-naval-950 rounded border border-naval-700 overflow-hidden flex items-center justify-center">
                  {/* Concentric Sonar range rings */}
                  <div className="absolute inset-0 flex items-center justify-center pointer-events-none opacity-30">
                    <div className="w-16 h-16 rounded-full border border-cyan-400" />
                    <div className="w-24 h-24 rounded-full border border-cyan-400 absolute" />
                  </div>
                  {/* Radar sweep */}
                  <div className="absolute inset-0 bg-gradient-to-tr from-cyan-500/10 to-transparent pointer-events-none animate-radar-sweep" />

                  {/* Threat Bounding Box */}
                  <div className="absolute border-2 border-red-500 bg-red-500/20 px-2 py-1 rounded text-center animate-pulse" style={{ left: '42%', top: '35%' }}>
                    <span className="font-mono text-[10px] font-bold text-white block">CONTACT-01</span>
                    <span className="font-mono text-[9px] text-red-300">92% CONF</span>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-1.5 font-mono text-[11px] text-slate-300">
                  <div>
                    <span className="text-slate-400">Class:</span> <strong className="text-red-300">{latestThreat.category}</strong>
                  </div>
                  <div>
                    <span className="text-slate-400">Confidence:</span> <strong className="text-white">{latestThreat.confidencePct}%</strong>
                  </div>
                  <div>
                    <span className="text-slate-400">Distance:</span> <strong className="text-white">{latestThreat.estimatedRangeM} m</strong>
                  </div>
                  <div>
                    <span className="text-slate-400">Bearing:</span> <strong className="text-white">{latestThreat.bearingDeg}°</strong>
                  </div>
                </div>

                <button
                  onClick={() => onNavigate('threats')}
                  className="w-full py-1.5 rounded bg-red-600 hover:bg-red-500 text-white font-mono font-bold text-xs tracking-wider transition-colors shadow-tactical-red"
                >
                  INSPECT CONTACT PIPELINE
                </button>
              </div>
            )}
          </div>

          {/* Subsystem Health Grid (Matching Ref Image 1 Panel 4) */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2 pb-1 border-b border-naval-750">
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">SYSTEM HEALTH</h3>
              <span className="text-[10px] font-mono text-emerald-400">0 CRITICAL FAULTS</span>
            </div>

            <div className="space-y-1.5 text-xs font-mono">
              <div className="flex items-center justify-between p-1.5 rounded bg-naval-850 border border-naval-750">
                <div className="flex items-center space-x-2">
                  <span className="w-2 h-2 rounded-full bg-emerald-400" />
                  <span className="text-slate-300">Propulsion Motors (2x T200)</span>
                </div>
                <span className="text-emerald-400 font-bold">2/2 OK</span>
              </div>

              <div className="flex items-center justify-between p-1.5 rounded bg-naval-850 border border-naval-750">
                <div className="flex items-center space-x-2">
                  <span className="w-2 h-2 rounded-full bg-emerald-400" />
                  <span className="text-slate-300">Battery & Power Bus (4S)</span>
                </div>
                <span className="text-emerald-400 font-bold">15.2V OK</span>
              </div>

              <div className="flex items-center justify-between p-1.5 rounded bg-naval-850 border border-naval-750">
                <div className="flex items-center space-x-2">
                  <span className="w-2 h-2 rounded-full bg-emerald-400" />
                  <span className="text-slate-300">Sensors (IMU/DVL/Depth)</span>
                </div>
                <span className="text-emerald-400 font-bold">LOCKED</span>
              </div>

              <div className="flex items-center justify-between p-1.5 rounded bg-naval-850 border border-naval-750">
                <div className="flex items-center space-x-2">
                  <span className="w-2 h-2 rounded-full bg-emerald-400" />
                  <span className="text-slate-300">Acoustic & SATCOM Comms</span>
                </div>
                <span className="text-emerald-400 font-bold">NOMINAL</span>
              </div>

              <div className="flex items-center justify-between p-1.5 rounded bg-naval-850 border border-naval-750">
                <div className="flex items-center space-x-2">
                  <span className="w-2 h-2 rounded-full bg-emerald-400" />
                  <span className="text-slate-300">Variable Ballast System (VBE)</span>
                </div>
                <span className="text-emerald-400 font-bold">0.0 L TRIM</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 3. RECENT EVENTS & LOGS TABLE (Bottom Section) */}
      <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
        <div className="flex items-center justify-between mb-2">
          <div className="flex items-center space-x-3">
            <h3 className="font-mono font-bold text-xs tracking-wider text-white">RECENT MISSION LOGS & AUDIT EVENTS</h3>
            <div className="flex space-x-1 text-[10px] font-mono">
              <button
                onClick={() => setSeverityFilter('ALL')}
                className={`px-2 py-0.5 rounded ${severityFilter === 'ALL' ? 'bg-cyan-600 text-white font-bold' : 'bg-naval-800 text-slate-400'}`}
              >
                ALL
              </button>
              <button
                onClick={() => setSeverityFilter('CRITICAL')}
                className={`px-2 py-0.5 rounded ${severityFilter === 'CRITICAL' ? 'bg-red-600 text-white font-bold' : 'bg-naval-800 text-slate-400'}`}
              >
                CRITICAL
              </button>
              <button
                onClick={() => setSeverityFilter('WARNING')}
                className={`px-2 py-0.5 rounded ${severityFilter === 'WARNING' ? 'bg-amber-600 text-black font-bold' : 'bg-naval-800 text-slate-400'}`}
              >
                WARNING
              </button>
            </div>
          </div>
          <button
            onClick={() => onNavigate('logging')}
            className="text-[11px] font-mono text-cyan-tactical hover:text-white flex items-center space-x-1"
          >
            <span>FULL LOG EXPLORER</span>
            <ArrowRight className="w-3 h-3" />
          </button>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left font-mono text-[11px]">
            <thead>
              <tr className="border-b border-naval-750 text-slate-400 text-[10px]">
                <th className="py-1.5 px-2">TIME</th>
                <th className="py-1.5 px-2">CATEGORY</th>
                <th className="py-1.5 px-2">SEVERITY</th>
                <th className="py-1.5 px-2">DESCRIPTION</th>
                <th className="py-1.5 px-2">SUBSYSTEM</th>
                <th className="py-1.5 px-2 text-right">ACTION</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800/60">
              {filteredEvents.slice(0, 5).map((evt) => (
                <tr key={evt.id} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2 px-2 text-cyan-400 font-semibold">{evt.timestamp}</td>
                  <td className="py-2 px-2 text-slate-300">{evt.category}</td>
                  <td className="py-2 px-2">
                    <span className={`px-1.5 py-0.5 rounded text-[10px] font-bold ${
                      evt.severity === 'CRITICAL'
                        ? 'bg-red-500/20 text-red-400 border border-red-500/40'
                        : evt.severity === 'WARNING'
                        ? 'bg-amber-500/20 text-amber-400 border border-amber-500/40'
                        : 'bg-cyan-500/10 text-cyan-300'
                    }`}>
                      {evt.severity}
                    </span>
                  </td>
                  <td className="py-2 px-2 text-slate-200 font-sans text-xs max-w-md truncate">
                    {evt.description}
                  </td>
                  <td className="py-2 px-2 text-slate-400">{evt.subsystem}</td>
                  <td className="py-2 px-2 text-right">
                    {evt.acknowledged ? (
                      <span className="text-emerald-400 text-[10px]">ACKNOWLEDGED</span>
                    ) : (
                      <button
                        onClick={() => acknowledgeEvent(evt.id, 'Duty Officer')}
                        className="px-2 py-0.5 rounded bg-naval-750 hover:bg-naval-700 text-cyan-tactical border border-cyan-500/30 text-[10px]"
                      >
                        ACK
                      </button>
                    )}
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

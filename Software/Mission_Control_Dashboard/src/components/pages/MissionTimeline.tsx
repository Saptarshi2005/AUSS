import React, { useState } from 'react';
import {
  Clock,
  CheckCircle2,
  AlertCircle,
  Play,
  RotateCcw,
  Calendar,
  Layers,
  ChevronRight,
  Anchor,
  ShieldAlert,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface MissionPhase {
  id: string;
  name: string;
  category: 'PRE_LAUNCH' | 'TRANSIT' | 'SURVEY' | 'LOITER' | 'ASCENT' | 'RECOVERY';
  startPlanned: string;
  endPlanned: string;
  durationMin: number;
  energyWh: number;
  status: 'COMPLETED' | 'IN_PROGRESS' | 'SCHEDULED';
  progressPct: number;
  waypointsCovered: string;
  description: string;
}

export const MissionTimeline: React.FC = () => {
  const { timeline, currentTimeS, totalDurationS } = useTelemetry();

  const [selectedPhase, setSelectedPhase] = useState<string>('PHASE-03');

  const phases: MissionPhase[] = [
    {
      id: 'PHASE-01',
      name: 'Pre-Dive Diagnostics & GNSS Fix',
      category: 'PRE_LAUNCH',
      startPlanned: 'T+00:00:00',
      endPlanned: 'T+00:08:00',
      durationMin: 8,
      energyWh: 9,
      status: 'COMPLETED',
      progressPct: 100,
      waypointsCovered: 'WP01',
      description: 'System health verification, pressure transducer zeroing, GNSS fix acquisition, acoustic modem handshake.',
    },
    {
      id: 'PHASE-02',
      name: 'Submergence & Transit to Basin Alpha',
      category: 'TRANSIT',
      startPlanned: 'T+00:08:00',
      endPlanned: 'T+00:22:00',
      durationMin: 14,
      energyWh: 16,
      status: 'COMPLETED',
      progressPct: 100,
      waypointsCovered: 'WP02 – WP04',
      description: 'Variable buoyancy bladder fill, descent to 14.0 m operational depth, transition from GNSS to DVL bottom track.',
    },
    {
      id: 'PHASE-03',
      name: 'Forward-Looking Sonar Lawnmower Survey',
      category: 'SURVEY',
      startPlanned: 'T+00:22:00',
      endPlanned: 'T+01:14:00',
      durationMin: 52,
      energyWh: 61,
      status: 'IN_PROGRESS',
      progressPct: 78,
      waypointsCovered: 'WP05 – WP13',
      description: 'Systematic 14m depth acoustic scan with 120° FLS, logging bathymetry contours and running YOLOv8 threat inference.',
    },
    {
      id: 'PHASE-04',
      name: 'Tactical Loiter & Diver Anomaly Investigation',
      category: 'LOITER',
      startPlanned: 'T+01:14:00',
      endPlanned: 'T+01:28:00',
      durationMin: 14,
      energyWh: 15,
      status: 'SCHEDULED',
      progressPct: 0,
      waypointsCovered: 'WP14 (DET-NO-005)',
      description: 'Station-keeping loiter at 12m depth, optical camera strobe burst, high-resolution sonar point cloud generation.',
    },
    {
      id: 'PHASE-05',
      name: 'Ascent to Surface & Emergency SATCOM Burst',
      category: 'ASCENT',
      startPlanned: 'T+01:28:00',
      endPlanned: 'T+01:38:00',
      durationMin: 10,
      energyWh: 11,
      status: 'SCHEDULED',
      progressPct: 0,
      waypointsCovered: 'WP15',
      description: 'Positive buoyancy purge, surface broach detection via pressure sensor, RockBLOCK Iridium SBD report transmission.',
    },
    {
      id: 'PHASE-06',
      name: 'Homing Transit & Wireless Dock Capture',
      category: 'RECOVERY',
      startPlanned: 'T+01:38:00',
      endPlanned: 'T+01:52:00',
      durationMin: 14,
      energyWh: 14,
      status: 'SCHEDULED',
      progressPct: 0,
      waypointsCovered: 'WP16 (DOCK)',
      description: 'Optical homing beacon lock, differential thrust alignment with charging cradle, inductive power coupling.',
    },
  ];

  const currentPhaseData = phases.find((p) => p.id === selectedPhase) || phases[2];

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Clock className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              04 · MISSION TIMELINE & EXECUTION PHASES
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-cyan-950/80 border border-cyan-500/80 text-cyan-300">
              PHASE 3 ACTIVE
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Mission AUSS-SIM-001 Harbour Survey Patrol · Total Planned Duration: 01:52:00 (112 minutes)
          </p>
        </div>

        <div className="font-mono text-xs text-right">
          <div className="text-slate-400 text-[10px]">CURRENT MISSION ELAPSED TIME</div>
          <div className="text-base font-bold text-cyan-tactical">{timeline.elapsedFormatted}</div>
        </div>
      </div>

      {/* Timeline Gantt / Progress Bar */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center text-slate-400 text-[11px] border-b border-naval-750 pb-2">
          <span className="font-bold text-white">MISSION CHRONOLOGY GANTT VIEW</span>
          <span>T+00:00:00 to T+01:52:00</span>
        </div>

        {/* Phase Blocks */}
        <div className="grid grid-cols-6 gap-1.5 h-12">
          {phases.map((p) => {
            const isSelected = p.id === selectedPhase;
            const isCompleted = p.status === 'COMPLETED';
            const isInProgress = p.status === 'IN_PROGRESS';

            return (
              <div
                key={p.id}
                onClick={() => setSelectedPhase(p.id)}
                className={`p-1.5 rounded border cursor-pointer transition-all flex flex-col justify-between ${
                  isSelected
                    ? 'ring-2 ring-cyan-400'
                    : ''
                } ${
                  isCompleted
                    ? 'bg-emerald-950/40 border-emerald-500/50 text-emerald-300'
                    : isInProgress
                    ? 'bg-cyan-950/60 border-cyan-400 text-cyan-200 animate-pulse'
                    : 'bg-naval-950 border-naval-750 text-slate-400'
                }`}
              >
                <div className="flex justify-between text-[10px] font-bold">
                  <span>{p.id}</span>
                  <span>{p.durationMin}m</span>
                </div>
                <div className="text-[9px] truncate">{p.name}</div>
                <div className="w-full bg-naval-950 rounded-full h-1 overflow-hidden">
                  <div
                    className={`h-full ${
                      isCompleted ? 'bg-emerald-400' : isInProgress ? 'bg-cyan-400' : 'bg-slate-700'
                    }`}
                    style={{ width: `${p.progressPct}%` }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Phase Detail Inspector & Milestones Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Phase Inspector (Left 60%) */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <div>
              <span className="text-slate-400 text-[10px]">SELECTED PHASE INSPECTION</span>
              <h3 className="text-sm font-bold text-white">{currentPhaseData.id}: {currentPhaseData.name}</h3>
            </div>
            <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
              currentPhaseData.status === 'COMPLETED'
                ? 'bg-emerald-950 text-emerald-300 border border-emerald-500'
                : currentPhaseData.status === 'IN_PROGRESS'
                ? 'bg-cyan-950 text-cyan-300 border border-cyan-400'
                : 'bg-naval-950 text-slate-400 border border-naval-750'
            }`}>
              {currentPhaseData.status}
            </span>
          </div>

          <p className="text-slate-300 font-sans text-xs leading-relaxed">
            {currentPhaseData.description}
          </p>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-2">
            <div className="bg-naval-950 p-2 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">SCHEDULED WINDOW</div>
              <div className="text-xs font-bold text-white mt-0.5">{currentPhaseData.startPlanned} - {currentPhaseData.endPlanned}</div>
            </div>
            <div className="bg-naval-950 p-2 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">EST. RUNTIME</div>
              <div className="text-xs font-bold text-cyan-tactical mt-0.5">{currentPhaseData.durationMin} minutes</div>
            </div>
            <div className="bg-naval-950 p-2 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">ENERGY DRAIN</div>
              <div className="text-xs font-bold text-purple-300 mt-0.5">{currentPhaseData.energyWh} Wh</div>
            </div>
            <div className="bg-naval-950 p-2 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">WAYPOINTS</div>
              <div className="text-xs font-bold text-emerald-400 mt-0.5">{currentPhaseData.waypointsCovered}</div>
            </div>
          </div>
        </div>

        {/* Milestone Events Checklist (Right 40%) */}
        <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
            MISSION EVENT CHRONICLE
          </h3>

          <div className="space-y-2 text-[11px]">
            <div className="flex items-start space-x-2 text-emerald-400">
              <CheckCircle2 className="w-3.5 h-3.5 mt-0.5 flex-shrink-0" />
              <div>
                <span className="text-slate-400">T+00:00:15</span> · Teensy 4.1 flight controller booted & verified.
              </div>
            </div>
            <div className="flex items-start space-x-2 text-emerald-400">
              <CheckCircle2 className="w-3.5 h-3.5 mt-0.5 flex-shrink-0" />
              <div>
                <span className="text-slate-400">T+00:07:45</span> · Surface GPS fix obtained; origin set at (0, 0).
              </div>
            </div>
            <div className="flex items-start space-x-2 text-emerald-400">
              <CheckCircle2 className="w-3.5 h-3.5 mt-0.5 flex-shrink-0" />
              <div>
                <span className="text-slate-400">T+00:12:30</span> · Submerged past 3.0m; acoustic modem channel initialized.
              </div>
            </div>
            <div className="flex items-start space-x-2 text-emerald-400">
              <CheckCircle2 className="w-3.5 h-3.5 mt-0.5 flex-shrink-0" />
              <div>
                <span className="text-slate-400">T+00:23:00</span> · Entered lawnmower survey grid at 14m depth.
              </div>
            </div>
            <div className="flex items-start space-x-2 text-cyan-300">
              <Clock className="w-3.5 h-3.5 mt-0.5 text-cyan-400 flex-shrink-0 animate-pulse" />
              <div>
                <span className="text-slate-400">T+01:06:10</span> · Diver threat anomaly detected (DET-NO-005).
              </div>
            </div>
            <div className="flex items-start space-x-2 text-slate-500">
              <span className="w-3.5 h-3.5 rounded-full border border-slate-700 mt-0.5 flex-shrink-0" />
              <div>
                <span className="text-slate-600">T+01:28:00 (PENDING)</span> · Ascend to surface for SATCOM burst.
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

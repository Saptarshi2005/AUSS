import React, { useState } from 'react';
import {
  History,
  Play,
  Pause,
  RotateCcw,
  FastForward,
  Bookmark,
  Clock,
  Layers,
  CheckCircle2,
  AlertTriangle,
  Compass,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface EventBookmark {
  timeS: number;
  timeFormatted: string;
  label: string;
  category: 'LAUNCH' | 'DIVE' | 'DETECTION' | 'FAILSAFE' | 'RECOVERY';
  description: string;
}

export const MissionReplayPage: React.FC = () => {
  const {
    currentTimeS,
    totalDurationS,
    simulationSpeed,
    isPaused,
    activeScenarioId,
    seekToTime,
    setSimulationSpeed,
    setIsPaused,
    restartSimulation,
    setActiveScenario,
    timeline,
    navigation,
    power,
  } = useTelemetry();

  const bookmarks: EventBookmark[] = [
    {
      timeS: 0,
      timeFormatted: 'T+00:00:00',
      label: 'Mission Launch & Surface Diagnostics',
      category: 'LAUNCH',
      description: 'Pre-dive system health checks, Bar30 zero calibration, GNSS position fix.',
    },
    {
      timeS: 480,
      timeFormatted: 'T+00:08:00',
      label: 'Submergence to 14.0m Operating Depth',
      category: 'DIVE',
      description: 'Variable buoyancy bladder fill, transition from surface GPS to DVL bottom track.',
    },
    {
      timeS: 1380,
      timeFormatted: 'T+00:23:00',
      label: 'Lawnmower Basin Survey Ingress',
      category: 'LAUNCH',
      description: 'Commence 120° FLS acoustic scan across 250m × 180m harbour grid.',
    },
    {
      timeS: 3970,
      timeFormatted: 'T+01:06:10',
      label: 'Diver Contact Anomaly DET-NO-005',
      category: 'DETECTION',
      description: 'Acoustic Doppler return triggered YOLOv8 neural inference (Confidence: 0.82).',
    },
    {
      timeS: 5280,
      timeFormatted: 'T+01:28:00',
      label: 'Low-Battery Failsafe Trigger (§4.7)',
      category: 'FAILSAFE',
      description: 'SOC crosses 20% safety reserve; vehicle initiates positive buoyancy emergency blow.',
    },
    {
      timeS: 6720,
      timeFormatted: 'T+01:52:00',
      label: 'Surface Recovery Station Homing',
      category: 'RECOVERY',
      description: 'Deploy SATCOM Iridium beacon and align with shore recovery cradle.',
    },
  ];

  const handleScrubberChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    seekToTime(Number(e.target.value));
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <History className="w-5 h-5 text-purple-400" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              20 · MISSION REPLAY CONSOLE & SITL DATASET SCRUBBER
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950 border border-purple-500/80 text-purple-300">
              SYNTHETIC SITL REPLAY
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Deterministic physics replay engine · Scenario testing, anomaly verification, and debriefing
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <select
            value={activeScenarioId}
            onChange={(e) => setActiveScenario(e.target.value)}
            className="bg-naval-950 border border-naval-700 text-xs font-mono text-cyan-tactical rounded px-2.5 py-1.5 focus:border-cyan-500 focus:outline-none"
          >
            <option value="AUSS-SIM-001">AUSS-SIM-001 · Harbour survey patrol — nominal</option>
            <option value="AUSS-SIM-002">AUSS-SIM-002 · Deep bathymetric transect</option>
            <option value="AUSS-SIM-003">AUSS-SIM-003 · Diver intruder contact interception</option>
            <option value="AUSS-SIM-004">AUSS-SIM-004 · Critical low-battery failsafe ascent</option>
            <option value="AUSS-SIM-005">AUSS-SIM-005 · Acoustic modem packet loss dropout</option>
          </select>
        </div>
      </div>

      {/* Main Scrubber Control Board (Matching Screenshot 1 & 2 Toolbar) */}
      <div className="bg-naval-900 border border-purple-500/50 rounded p-4 space-y-4 font-mono text-xs shadow-md">
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3">
          <div className="flex items-center space-x-3">
            <button
              onClick={() => setIsPaused(!isPaused)}
              className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 rounded text-white font-bold flex items-center space-x-1.5 transition-colors"
            >
              {isPaused ? <Play className="w-4 h-4 text-emerald-400" /> : <Pause className="w-4 h-4 text-amber-400" />}
              <span>{isPaused ? 'Resume Replay' : 'Pause Replay'}</span>
            </button>

            <button
              onClick={restartSimulation}
              className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 rounded text-slate-300 hover:text-white flex items-center space-x-1.5 transition-colors"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>Rewind to T+00:00</span>
            </button>
          </div>

          {/* Speed Selector */}
          <div className="flex items-center space-x-1">
            <span className="text-slate-400 text-[10px] mr-1">PLAYBACK SPEED:</span>
            {[1, 2, 5, 10, 20, 50].map((spd) => (
              <button
                key={spd}
                onClick={() => setSimulationSpeed(spd)}
                className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                  simulationSpeed === spd
                    ? 'bg-purple-600 text-white'
                    : 'bg-naval-950 text-slate-400 hover:text-white'
                }`}
              >
                {spd}x
              </button>
            ))}
          </div>
        </div>

        {/* Master Slider */}
        <div className="space-y-1.5 pt-2">
          <div className="flex justify-between items-center text-xs">
            <span className="text-purple-300 font-bold text-sm">{timeline.elapsedFormatted}</span>
            <span className="text-slate-500">Total Duration: 01:52:00</span>
          </div>

          <input
            type="range"
            min="0"
            max={totalDurationS}
            value={currentTimeS}
            onChange={handleScrubberChange}
            className="w-full accent-purple-400 cursor-pointer h-2 bg-naval-950 rounded-lg"
          />
        </div>
      </div>

      {/* Event Bookmarks (Click to jump immediately to event) */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <div className="flex items-center space-x-2">
            <Bookmark className="w-4 h-4 text-cyan-tactical" />
            <span className="font-bold text-white text-xs">KEY MISSION EVENT BOOKMARKS (CLICK TO SEEK)</span>
          </div>
          <span className="text-slate-400 text-[10px]">6 Pre-Indexed Events</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          {bookmarks.map((bm) => (
            <div
              key={bm.timeS}
              onClick={() => seekToTime(bm.timeS)}
              className="p-3 rounded bg-naval-950 border border-naval-800 hover:border-purple-400 cursor-pointer transition-all space-y-1.5"
            >
              <div className="flex justify-between items-center">
                <span className="text-purple-300 font-bold text-xs">{bm.timeFormatted}</span>
                <span
                  className={`px-1.5 py-0.2 rounded text-[9px] font-bold ${
                    bm.category === 'DETECTION'
                      ? 'bg-red-950 text-red-300 border border-red-800'
                      : bm.category === 'FAILSAFE'
                      ? 'bg-amber-950 text-amber-300 border border-amber-800'
                      : 'bg-naval-800 text-slate-300'
                  }`}
                >
                  {bm.category}
                </span>
              </div>
              <div className="text-white font-semibold text-xs">{bm.label}</div>
              <div className="text-[10px] text-slate-400 font-sans leading-relaxed">{bm.description}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

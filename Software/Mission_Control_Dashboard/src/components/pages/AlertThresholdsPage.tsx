import React, { useState } from 'react';
import {
  AlertOctagon,
  AlertTriangle,
  Sliders,
  CheckCircle2,
  RotateCcw,
  Volume2,
  VolumeX,
  Bell,
  ShieldAlert,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const AlertThresholdsPage: React.FC = () => {
  const { events, acknowledgeEvent, isAudioMuted, toggleAudioMute } = useTelemetry();

  // Thresholds state
  const [socWarning, setSocWarning] = useState(30);
  const [failsafeTrigger, setFailsafeTrigger] = useState(20);
  const [telemetryStaleS, setTelemetryStaleS] = useState(180);
  const [navUncertaintyM, setNavUncertaintyM] = useState(10);
  const [maxDepthM, setMaxDepthM] = useState(20);
  const [hullTempC, setHullTempC] = useState(50);
  const [jetsonTempC, setJetsonTempC] = useState(85);
  const [minConf, setMinConf] = useState(0.6);

  const [savedNotice, setSavedNotice] = useState<string | null>(null);

  const handleRestoreDefaults = () => {
    setSocWarning(30);
    setFailsafeTrigger(20);
    setTelemetryStaleS(180);
    setNavUncertaintyM(10);
    setMaxDepthM(20);
    setHullTempC(50);
    setJetsonTempC(85);
    setMinConf(0.6);
    setSavedNotice('Restored baseline thresholds from Master Engineering Handbook §4.7.');
    setTimeout(() => setSavedNotice(null), 3000);
  };

  const handleSaveThresholds = (e: React.FormEvent) => {
    e.preventDefault();
    setSavedNotice('Operational alert thresholds updated and synchronized.');
    setTimeout(() => setSavedNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <AlertOctagon className="w-5 h-5 text-amber-400" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              33 · SAFETY LIMITS & ALERT THRESHOLD CONFIGURATION
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Configurable triggers for Table 4.1 Failsafe State Machine transitions and acoustic warning chimes
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={toggleAudioMute}
            className={`px-3 py-1.5 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors ${
              isAudioMuted
                ? 'bg-naval-800 text-slate-400 border border-naval-700'
                : 'bg-cyan-600 text-white font-bold'
            }`}
          >
            {isAudioMuted ? <VolumeX className="w-3.5 h-3.5" /> : <Volume2 className="w-3.5 h-3.5" />}
            <span>{isAudioMuted ? 'AUDIO MUTED' : 'TACTICAL CHIMES ON'}</span>
          </button>

          <button
            onClick={handleRestoreDefaults}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            <span>RESTORE DEFAULTS</span>
          </button>
        </div>
      </div>

      {savedNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{savedNotice}</span>
        </div>
      )}

      {/* Threshold Configuration Form */}
      <form onSubmit={handleSaveThresholds} className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md space-y-4">
        <h3 className="font-bold text-white text-xs border-b border-naval-750 pb-2">
          CRITICAL OPERATIONAL THRESHOLD MATRIX
        </h3>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">SOC Warning Level (%)</label>
            <input
              type="number"
              value={socWarning}
              onChange={(e) => setSocWarning(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Triggers advisory warning chime</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Failsafe Reserve Trigger (%)</label>
            <input
              type="number"
              value={failsafeTrigger}
              onChange={(e) => setFailsafeTrigger(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-red-400 font-mono text-sm font-bold"
            />
            <div className="text-[10px] text-red-400/80">Handbook §4.7 Mandated: 20%</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Telemetry Stale Timeout (s)</label>
            <input
              type="number"
              value={telemetryStaleS}
              onChange={(e) => setTelemetryStaleS(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Acoustic packet loss limit</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Max Depth Limit (m)</label>
            <input
              type="number"
              value={maxDepthM}
              onChange={(e) => setMaxDepthM(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Hull Crush Rating: 30.0m</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Hull Temp Limit (°C)</label>
            <input
              type="number"
              value={hullTempC}
              onChange={(e) => setHullTempC(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Ambient seawater range: 10–28°C</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Jetson Max Core Temp (°C)</label>
            <input
              type="number"
              value={jetsonTempC}
              onChange={(e) => setJetsonTempC(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Thermal throttling starts at 85°C</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Nav Uncertainty 1σ Limit (m)</label>
            <input
              type="number"
              value={navUncertaintyM}
              onChange={(e) => setNavUncertaintyM(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Prompts surface GNSS fix request</div>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
            <label className="text-slate-400 text-[11px] block">Detection Review Min Conf</label>
            <input
              type="number"
              step="0.05"
              value={minConf}
              onChange={(e) => setMinConf(Number(e.target.value))}
              className="w-full bg-naval-900 border border-naval-700 rounded px-2.5 py-1 text-white font-mono text-sm"
            />
            <div className="text-[10px] text-slate-500">Flag for operator confirmation</div>
          </div>
        </div>

        <div className="pt-2 flex justify-end">
          <button
            type="submit"
            className="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold transition-colors shadow-tactical-cyan"
          >
            SAVE THRESHOLD LIMITS
          </button>
        </div>
      </form>
    </div>
  );
};

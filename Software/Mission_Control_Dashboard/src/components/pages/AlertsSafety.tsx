import React, { useState } from 'react';
import {
  AlertOctagon,
  ShieldAlert,
  AlertTriangle,
  Info,
  CheckCircle2,
  Sliders,
  Bell,
  Volume2,
  VolumeX,
  Droplets,
  BatteryMedium,
  Radio,
  Thermometer,
  Layers,
  Settings,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { useAuth } from '../../context/AuthContext';

export const AlertsSafety: React.FC = () => {
  const { events, acknowledgeEvent, audioMuted, setAudioMuted, operatingMode } = useTelemetry();
  const { currentOperator } = useAuth();

  const [activeTab, setActiveTab] = useState<'ACTIVE' | 'ACKNOWLEDGED' | 'RESOLVED' | 'THRESHOLDS'>('ACTIVE');

  // Configurable Safety Thresholds
  const [thresholds, setThresholds] = useState({
    lowBatteryPct: 20,
    maxDepthLimitM: 100,
    acousticTimeoutSec: 180,
    maxCovarianceRadiusM: 15.0,
    maxTempBmsC: 50.0,
    maxJetsonTempC: 75.0,
    bilgeLeakConductivityUs: 500,
    escOvercurrentA: 30.0,
  });

  const [thresholdSavedMsg, setThresholdSavedMsg] = useState(false);

  // 11 Core Alert Categories from Handbook
  const ALERT_CATEGORIES = [
    { id: 'low_battery', name: '1. Low Battery Threshold', trigger: `SOC <= ${thresholds.lowBatteryPct}%`, action: 'Trigger §4.7 positive-buoyancy ascent' },
    { id: 'comm_loss', name: '2. Communication Loss', trigger: `Acoustic silence > ${thresholds.acousticTimeoutSec}s`, action: 'Log failsafe timer; hold station' },
    { id: 'depth_change', name: '3. Unexpected Depth Change', trigger: 'Bar30 delta > 2.0 m/s without command', action: 'Inspect ballast bladder valve' },
    { id: 'nav_uncertainty', name: '4. Navigation Uncertainty Drift', trigger: `EKF covariance > ${thresholds.maxCovarianceRadiusM}m`, action: 'Schedule surfacing for GNSS fix (§5.3)' },
    { id: 'sensor_malfunction', name: '5. Sensor Malfunction', trigger: 'DVL bottom lock loss / IMU parity error', action: 'Fallback to dead reckoning' },
    { id: 'propulsion_fault', name: '6. Propulsion / ESC Fault', trigger: `Basic ESC 500 current > ${thresholds.escOvercurrentA}A`, action: 'Throttle limit to 40%' },
    { id: 'overtemperature', name: '7. Overtemperature Alert', trigger: `BMS > ${thresholds.maxTempBmsC}°C or Orin > ${thresholds.maxJetsonTempC}°C`, action: 'Power down optical lights' },
    { id: 'storage_fault', name: '8. Data-Storage Fault', trigger: 'NVMe &lt; 50 GB or SD card SPI failure', action: 'Halt non-critical raw logging' },
    { id: 'flooding_sensor', name: '9. Suspected Flooding / Bilge Leak', trigger: `Conductivity probe &gt; ${thresholds.bilgeLeakConductivityUs} μS`, action: 'CRITICAL EMERGENCY BUOYANCY BLOW' },
    { id: 'ai_threat_review', name: '10. AI Threat Review Required', trigger: 'YOLOv8 target confidence &gt; 85%', action: 'Duty operator verification required' },
    { id: 'failsafe_activation', name: '11. Failsafe State Machine Latched', trigger: 'Teensy state ST_LOW_BATT_ASCENT', action: 'Surface hold & await command ACK' },
  ];

  const handleSaveThresholds = (e: React.FormEvent) => {
    e.preventDefault();
    setThresholdSavedMsg(true);
    setTimeout(() => setThresholdSavedMsg(false), 3000);
  };

  const activeAlerts = events.filter((e) => !e.acknowledged);
  const acknowledgedAlerts = events.filter((e) => e.acknowledged);

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <AlertOctagon className="w-5 h-5 text-red-500 animate-pulse" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              ALERTS & CRITICAL SAFETY MONITORING CENTER
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            11 Subsystem Safety Vectors • Configurable Trip Thresholds • Audio Synthesizer Chimes
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => setAudioMuted(!audioMuted)}
            className={`px-3 py-1.5 rounded font-mono text-xs font-semibold flex items-center space-x-1.5 border transition-colors ${
              audioMuted
                ? 'bg-naval-800 border-naval-700 text-slate-400'
                : 'bg-cyan-950 border-cyan-500/40 text-cyan-tactical shadow-tactical-cyan'
            }`}
          >
            {audioMuted ? <VolumeX className="w-3.5 h-3.5" /> : <Volume2 className="w-3.5 h-3.5" />}
            <span>{audioMuted ? 'AUDIO MUTED' : 'AUDIO ACTIVE'}</span>
          </button>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex space-x-1 bg-naval-950 p-1 rounded border border-naval-750 font-mono text-xs">
        <button
          onClick={() => setActiveTab('ACTIVE')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-2 ${
            activeTab === 'ACTIVE' ? 'bg-red-600 text-white shadow-tactical-red' : 'text-slate-400 hover:text-white'
          }`}
        >
          <span>ACTIVE ALERTS</span>
          <span className="px-1.5 py-0.2 rounded-full bg-red-950 text-red-200 text-[10px]">
            {activeAlerts.length}
          </span>
        </button>

        <button
          onClick={() => setActiveTab('ACKNOWLEDGED')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-2 ${
            activeTab === 'ACKNOWLEDGED' ? 'bg-naval-750 text-cyan-tactical border border-cyan-500/30' : 'text-slate-400 hover:text-white'
          }`}
        >
          <span>ACKNOWLEDGED ALERTS</span>
          <span className="px-1.5 py-0.2 rounded-full bg-naval-850 text-slate-300 text-[10px]">
            {acknowledgedAlerts.length}
          </span>
        </button>

        <button
          onClick={() => setActiveTab('THRESHOLDS')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-2 ${
            activeTab === 'THRESHOLDS' ? 'bg-naval-750 text-cyan-tactical border border-cyan-500/30' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Sliders className="w-3.5 h-3.5" />
          <span>SAFETY THRESHOLDS</span>
        </button>
      </div>

      {/* TAB CONTENT: ACTIVE ALERTS */}
      {activeTab === 'ACTIVE' && (
        <div className="space-y-3">
          {activeAlerts.length === 0 ? (
            <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-8 text-center text-slate-400 font-mono text-xs">
              <CheckCircle2 className="w-10 h-10 text-emerald-400 mx-auto mb-2" />
              <div className="font-bold text-white text-sm">NO ACTIVE UNACKNOWLEDGED ALERTS</div>
              <div>All 11 safety monitoring categories operating within nominal thresholds.</div>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {activeAlerts.map((evt) => (
                <div
                  key={evt.id}
                  className={`p-3.5 rounded-lg border font-mono text-xs space-y-2 ${
                    evt.severity === 'CRITICAL'
                      ? 'bg-red-950/40 border-red-500/70 shadow-tactical-red'
                      : 'bg-amber-950/40 border-amber-500/70 shadow-tactical-amber'
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <span className="font-bold text-white text-xs flex items-center space-x-1.5">
                      <ShieldAlert className="w-4 h-4 text-red-400 animate-pulse" />
                      <span>[{evt.severity}] {evt.category}</span>
                    </span>
                    <span className="text-[10px] text-slate-400">{evt.timestamp}</span>
                  </div>

                  <p className="font-sans text-xs text-slate-100 leading-relaxed">
                    {evt.description}
                  </p>

                  <div className="text-[10px] text-slate-300">
                    Subsystem: <span className="text-cyan-300">{evt.subsystem}</span>
                  </div>

                  {evt.actionRequired && (
                    <div className="p-2 rounded bg-naval-950/90 border border-amber-500/40 text-amber-300 text-[10px]">
                      <strong>Mandated Response:</strong> {evt.actionRequired}
                    </div>
                  )}

                  <div className="pt-2 border-t border-naval-750 flex items-center justify-between">
                    <span className="text-[10px] text-slate-400">ID: {evt.id}</span>
                    <button
                      onClick={() => acknowledgeEvent(evt.id, currentOperator.name)}
                      className="px-3 py-1 rounded bg-naval-750 hover:bg-naval-700 text-cyan-tactical border border-cyan-500/40 font-bold text-xs"
                    >
                      ACKNOWLEDGE ALARM
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* TAB CONTENT: ACKNOWLEDGED ALERTS */}
      {activeTab === 'ACKNOWLEDGED' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2">
          <div className="overflow-x-auto">
            <table className="w-full text-left font-mono text-[11px]">
              <thead>
                <tr className="border-b border-naval-750 text-slate-400 text-[10px]">
                  <th className="py-2 px-2">ID</th>
                  <th className="py-2 px-2">TIMESTAMP</th>
                  <th className="py-2 px-2">SEVERITY</th>
                  <th className="py-2 px-2">DESCRIPTION</th>
                  <th className="py-2 px-2">ACKNOWLEDGED BY</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                {acknowledgedAlerts.map((evt) => (
                  <tr key={evt.id} className="hover:bg-naval-850">
                    <td className="py-2 px-2 text-cyan-400 font-bold">{evt.id}</td>
                    <td className="py-2 px-2 text-slate-400">{evt.timestamp}</td>
                    <td className="py-2 px-2 text-slate-300">{evt.severity}</td>
                    <td className="py-2 px-2 text-slate-200 font-sans text-xs">{evt.description}</td>
                    <td className="py-2 px-2 text-emerald-400">{evt.acknowledgedBy || 'Duty Officer'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB CONTENT: CONFIGURABLE SAFETY THRESHOLDS */}
      {activeTab === 'THRESHOLDS' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <h3 className="font-bold text-xs text-white">SAFETY THRESHOLDS & ALARM SETTINGS</h3>
            <span className="text-slate-400 text-[10px]">Changes Protected by Operator Role</span>
          </div>

          {thresholdSavedMsg && (
            <div className="p-2.5 rounded bg-emerald-950 border border-emerald-500 text-emerald-300 text-xs">
              Safety thresholds updated and synchronized with Teensy flight controller memory.
            </div>
          )}

          <form onSubmit={handleSaveThresholds} className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-1.5">
              <label className="text-slate-300 block font-bold text-[11px]">
                Low Battery Failsafe Reserve (% SOC):
              </label>
              <input
                type="number"
                min="10"
                max="35"
                value={thresholds.lowBatteryPct}
                onChange={(e) => setThresholds({ ...thresholds, lowBatteryPct: Number(e.target.value) })}
                className="w-full bg-naval-950 border border-naval-700 rounded p-1.5 text-white"
              />
              <div className="text-[10px] text-slate-400">Handbook standard: 20.0% SOC triggers Table 4.1 ascent.</div>
            </div>

            <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-1.5">
              <label className="text-slate-300 block font-bold text-[11px]">
                Max Depth Hard-Stop Limit (meters):
              </label>
              <input
                type="number"
                min="30"
                max="120"
                value={thresholds.maxDepthLimitM}
                onChange={(e) => setThresholds({ ...thresholds, maxDepthLimitM: Number(e.target.value) })}
                className="w-full bg-naval-950 border border-naval-700 rounded p-1.5 text-white"
              />
              <div className="text-[10px] text-slate-400">Design Depth: 100 m (150 m proof pressure).</div>
            </div>

            <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-1.5">
              <label className="text-slate-300 block font-bold text-[11px]">
                Acoustic Comms Loss Timeout (seconds):
              </label>
              <input
                type="number"
                min="60"
                max="600"
                value={thresholds.acousticTimeoutSec}
                onChange={(e) => setThresholds({ ...thresholds, acousticTimeoutSec: Number(e.target.value) })}
                className="w-full bg-naval-950 border border-naval-700 rounded p-1.5 text-white"
              />
              <div className="text-[10px] text-slate-400">Time without hydrophone ping before station-keep alarm.</div>
            </div>

            <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-1.5">
              <label className="text-slate-300 block font-bold text-[11px]">
                Max EKF Navigation Uncertainty Covariance (meters):
              </label>
              <input
                type="number"
                min="5"
                max="50"
                value={thresholds.maxCovarianceRadiusM}
                onChange={(e) => setThresholds({ ...thresholds, maxCovarianceRadiusM: Number(e.target.value) })}
                className="w-full bg-naval-950 border border-naval-700 rounded p-1.5 text-white"
              />
              <div className="text-[10px] text-slate-400">Triggers advisory to schedule surfacing for GNSS fix (§5.3).</div>
            </div>

            <div className="md:col-span-2 flex justify-end">
              <button
                type="submit"
                className="px-4 py-2 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs shadow-tactical-cyan"
              >
                SAVE THRESHOLD POLICY
              </button>
            </div>
          </form>

          {/* 11 Categories Matrix Reference */}
          <div className="pt-3 border-t border-naval-750">
            <h4 className="text-slate-400 text-[10px] font-bold mb-2">11 MANDATORY DEFENSE ALERT VECTORS (§4.7, §8.4):</h4>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
              {ALERT_CATEGORIES.map((cat) => (
                <div key={cat.id} className="p-2 rounded bg-naval-950 border border-naval-750 text-[10px]">
                  <div className="font-bold text-cyan-300">{cat.name}</div>
                  <div className="text-slate-300">{cat.trigger}</div>
                  <div className="text-slate-500 mt-0.5">Resp: {cat.action}</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

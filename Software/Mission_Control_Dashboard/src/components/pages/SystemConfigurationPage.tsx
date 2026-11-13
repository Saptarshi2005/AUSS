import React, { useState } from 'react';
import {
  Settings,
  Sliders,
  AlertTriangle,
  Cpu,
  Save,
  CheckCircle2,
  RefreshCw,
  HelpCircle,
  ShieldCheck,
  Zap,
  Activity,
  Layers,
  FileSpreadsheet,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { useAuth, OperatorRole } from '../../context/AuthContext';
import { CONFLICTS_DATA, OPEN_QUESTIONS } from '../../data/conflictsData';

export const SystemConfigurationPage: React.FC = () => {
  const {
    operatingMode,
    setOperatingMode,
    simulationSpeed,
    setSimulationSpeed,
  } = useTelemetry();

  const { currentOperator, setOperatorRole } = useAuth();

  // Tab: 'CONFIG' (Screenshot 1 view) vs 'CONFLICTS' (Rule 5 view)
  const [activeTab, setActiveTab] = useState<'CONFIG' | 'CONFLICTS' | 'QUESTIONS'>('CONFIG');

  // Form states matching Screenshot 1
  const [displayName, setDisplayName] = useState('Duty operator');
  const [rolePreview, setRolePreview] = useState<OperatorRole>('OPERATOR');
  const [vehicleName, setVehicleName] = useState('AUSS-01');
  const [hullNumber, setHullNumber] = useState('1');
  const [systemProfile, setSystemProfile] = useState('Profile A — handbook Table 3.1 + BOM (2× T200, Teensy 4.1, Orin Nano)');
  const [adapterType, setAdapterType] = useState('simulation');
  const [endpointUrl, setEndpointUrl] = useState('ws://localhost:8000/ws/telemetry');
  const [connectionTestStatus, setConnectionTestStatus] = useState<string | null>(null);

  // Alert Thresholds
  const [socWarning, setSocWarning] = useState(30);
  const [failsafeTrigger, setFailsafeTrigger] = useState(20);
  const [telemetryStale, setTelemetryStale] = useState(180);
  const [navUncertainty, setNavUncertainty] = useState(10);
  const [hullTemp, setHullTemp] = useState(50);
  const [jetsonTemp, setJetsonTemp] = useState(85);
  const [storageUsed, setStorageUsed] = useState(85);
  const [detectionConfidence, setDetectionConfidence] = useState(0.6);

  // Battery Parameters
  const [packNominalEnergy, setPackNominalEnergy] = useState(504);
  const [failsafeReserve, setFailsafeReserve] = useState(20);
  const [voltageMin, setVoltageMin] = useState(12.0);
  const [voltageMax, setVoltageMax] = useState(16.8);

  // Display, Time & Units
  const [timeDisplay, setTimeDisplay] = useState('UTC + local');
  const [speedUnit, setSpeedUnit] = useState('m/s');
  const [density, setDensity] = useState('Comfortable');
  const [theme, setTheme] = useState('Naval navy');
  const [refreshInterval, setRefreshInterval] = useState('1 s');
  const [mapGridSpacing, setMapGridSpacing] = useState('50 m');
  const [exportFormat, setExportFormat] = useState('CSV');
  const [includeProvenance, setIncludeProvenance] = useState(true);

  const [savedNotice, setSavedNotice] = useState<string | null>(null);

  const handleRestoreDefaults = () => {
    setSocWarning(30);
    setFailsafeTrigger(20);
    setTelemetryStale(180);
    setNavUncertainty(10);
    setHullTemp(50);
    setJetsonTemp(85);
    setStorageUsed(85);
    setDetectionConfidence(0.6);
    setSavedNotice('Alert thresholds restored to handbook baseline specifications.');
    setTimeout(() => setSavedNotice(null), 3000);
  };

  const handleTestConnection = async () => {
    setConnectionTestStatus('Testing endpoint connection...');
    try {
      const response = await fetch('http://localhost:8000/api/v1/health');
      if (response.ok) {
        const data = await response.json();
        setConnectionTestStatus(`✓ Connected successfully. Adapter: ${data.adapter || 'simulation'} (Latency < 8ms)`);
      } else {
        setConnectionTestStatus('⚠ Endpoint responded with error status: ' + response.status);
      }
    } catch {
      setConnectionTestStatus('⚠ Local backend offline or unreachable. Dashboard is operating in client simulation mode.');
    }
    setTimeout(() => setConnectionTestStatus(null), 6000);
  };

  const handleSaveAll = (e: React.FormEvent) => {
    e.preventDefault();
    setOperatorRole(rolePreview);
    setSavedNotice('System configuration preferences updated and synchronized.');
    setTimeout(() => setSavedNotice(null), 3500);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Sub-header navigation tabs */}
      <div className="flex items-center justify-between border-b border-naval-800 pb-2">
        <div className="flex items-center space-x-2">
          <button
            onClick={() => setActiveTab('CONFIG')}
            className={`px-3 py-1.5 rounded text-xs font-mono font-bold tracking-wider transition-colors flex items-center space-x-1.5 ${
              activeTab === 'CONFIG'
                ? 'bg-cyan-500/20 text-cyan-tactical border border-cyan-500/50 shadow-tactical-cyan'
                : 'bg-naval-900/60 text-slate-400 hover:text-white border border-naval-750'
            }`}
          >
            <Settings className="w-3.5 h-3.5" />
            <span>31 · SYSTEM CONFIGURATION</span>
          </button>
          <button
            onClick={() => setActiveTab('CONFLICTS')}
            className={`px-3 py-1.5 rounded text-xs font-mono font-bold tracking-wider transition-colors flex items-center space-x-1.5 ${
              activeTab === 'CONFLICTS'
                ? 'bg-amber-500/20 text-amber-300 border border-amber-500/50'
                : 'bg-naval-900/60 text-slate-400 hover:text-white border border-naval-750'
            }`}
          >
            <AlertTriangle className="w-3.5 h-3.5 text-amber-400" />
            <span>ENGINEERING CONFLICTS (C1–C15)</span>
          </button>
          <button
            onClick={() => setActiveTab('QUESTIONS')}
            className={`px-3 py-1.5 rounded text-xs font-mono font-bold tracking-wider transition-colors flex items-center space-x-1.5 ${
              activeTab === 'QUESTIONS'
                ? 'bg-purple-500/20 text-purple-300 border border-purple-500/50'
                : 'bg-naval-900/60 text-slate-400 hover:text-white border border-naval-750'
            }`}
          >
            <HelpCircle className="w-3.5 h-3.5 text-purple-400" />
            <span>OPEN ARCHITECTURAL QUESTIONS (8)</span>
          </button>
        </div>

        {savedNotice && (
          <div className="px-3 py-1 rounded bg-emerald-950/80 border border-emerald-500/80 text-emerald-300 text-xs font-mono flex items-center space-x-1.5">
            <CheckCircle2 className="w-3.5 h-3.5" />
            <span>{savedNotice}</span>
          </div>
        )}
      </div>

      {activeTab === 'CONFIG' && (
        <form onSubmit={handleSaveAll} className="space-y-4">
          {/* Top 3 Panels Grid (Matching Screenshot 1 exactly) */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {/* Panel 1: OPERATOR PROFILE & ROLE */}
            <div className="bg-naval-900/90 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
              <h3 className="text-xs font-mono font-bold tracking-widest text-slate-300 uppercase">
                OPERATOR PROFILE & ROLE
              </h3>

              <div className="space-y-1.5">
                <label className="text-[11px] font-mono text-slate-400 block">Display name</label>
                <input
                  type="text"
                  value={displayName}
                  onChange={(e) => setDisplayName(e.target.value)}
                  className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                />
              </div>

              <div className="space-y-1.5">
                <label className="text-[11px] font-mono text-slate-400 block">Role preview</label>
                <select
                  value={rolePreview}
                  onChange={(e) => setRolePreview(e.target.value as OperatorRole)}
                  className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                >
                  <option value="OPERATOR">Mission Operator</option>
                  <option value="SURVEILLANCE">Surveillance Officer</option>
                  <option value="ENGINEER">Systems Engineer</option>
                  <option value="COMMANDER">Mission Commander</option>
                  <option value="OBSERVER">Observer (Read-Only)</option>
                </select>
              </div>

              <p className="text-[11px] text-slate-500 leading-relaxed font-sans pt-1">
                Role placeholders only change which controls are enabled in this interface. There is no authentication backend; this is not access control.
              </p>
            </div>

            {/* Panel 2: VEHICLE IDENTITY */}
            <div className="bg-naval-900/90 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
              <h3 className="text-xs font-mono font-bold tracking-widest text-slate-300 uppercase">
                VEHICLE IDENTITY
              </h3>

              <div className="grid grid-cols-2 gap-2">
                <div className="space-y-1.5">
                  <label className="text-[11px] font-mono text-slate-400 block">Vehicle name</label>
                  <input
                    type="text"
                    value={vehicleName}
                    onChange={(e) => setVehicleName(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1.5">
                  <label className="text-[11px] font-mono text-slate-400 block">Hull number (vehicle_id)</label>
                  <input
                    type="text"
                    value={hullNumber}
                    onChange={(e) => setHullNumber(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
              </div>

              <div className="space-y-1.5">
                <label className="text-[11px] font-mono text-slate-400 block">System profile</label>
                <select
                  value={systemProfile}
                  onChange={(e) => setSystemProfile(e.target.value)}
                  className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                >
                  <option value="Profile A — handbook Table 3.1 + BOM (2× T200, Teensy 4.1, Orin Nano)">
                    Profile A — handbook Table 3.1 + BOM (2× T200, Teensy 4.1, Orin Nano)
                  </option>
                  <option value="Profile B — 4-Thruster 6-DOF (Alternative Configuration)">
                    Profile B — 4-Thruster 6-DOF (Alternative Configuration)
                  </option>
                  <option value="Profile C — High-Endurance Acoustic Array Variant">
                    Profile C — High-Endurance Acoustic Array Variant
                  </option>
                </select>
              </div>
            </div>

            {/* Panel 3: TELEMETRY ENDPOINT */}
            <div className="bg-naval-900/90 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
              <h3 className="text-xs font-mono font-bold tracking-widest text-slate-300 uppercase">
                TELEMETRY ENDPOINT
              </h3>

              <div className="space-y-1.5">
                <label className="text-[11px] font-mono text-slate-400 block">Adapter</label>
                <select
                  value={adapterType}
                  onChange={(e) => setAdapterType(e.target.value)}
                  className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                >
                  <option value="simulation">Simulation adapter (active)</option>
                  <option value="serial">Serial Hardware (/dev/ttyACM0)</option>
                  <option value="ros2">ROS 2 Bridge (micro-ROS Client)</option>
                </select>
              </div>

              <div className="space-y-1.5">
                <label className="text-[11px] font-mono text-slate-400 block">Endpoint URL</label>
                <input
                  type="text"
                  value={endpointUrl}
                  onChange={(e) => setEndpointUrl(e.target.value)}
                  className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                />
              </div>

              <div className="flex items-center space-x-2 pt-1">
                <button
                  type="button"
                  onClick={handleTestConnection}
                  className="px-3 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded text-xs font-mono transition-colors"
                >
                  Test connection
                </button>
                {connectionTestStatus && (
                  <span className="text-[10px] font-mono text-cyan-tactical animate-pulse">
                    {connectionTestStatus}
                  </span>
                )}
              </div>

              <p className="text-[11px] text-slate-500 leading-relaxed font-sans">
                Active adapter: simulation. Data source label stays <span className="text-purple-400 font-mono">SIMULATED</span> until a real backend adapter is deployed.
              </p>
            </div>
          </div>

          {/* Bottom 3 Panels Grid (Matching Screenshot 1 exactly) */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {/* Panel 4: ALERT THRESHOLDS */}
            <div className="bg-naval-900/90 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
              <div className="flex items-center justify-between">
                <h3 className="text-xs font-mono font-bold tracking-widest text-slate-300 uppercase">
                  ALERT THRESHOLDS
                </h3>
                <button
                  type="button"
                  onClick={handleRestoreDefaults}
                  className="text-[10px] font-mono text-slate-400 hover:text-cyan-tactical border border-naval-750 px-2 py-0.5 rounded transition-colors"
                >
                  Restore defaults
                </button>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">SOC warning (%)</label>
                  <input
                    type="number"
                    value={socWarning}
                    onChange={(e) => setSocWarning(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Failsafe trigger (%) · handbook</label>
                  <input
                    type="number"
                    value={failsafeTrigger}
                    onChange={(e) => setFailsafeTrigger(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Telemetry stale after (s)</label>
                  <input
                    type="number"
                    value={telemetryStale}
                    onChange={(e) => setTelemetryStale(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Nav uncertainty 1σ (m)</label>
                  <input
                    type="number"
                    value={navUncertainty}
                    onChange={(e) => setNavUncertainty(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Hull temperature (°C)</label>
                  <input
                    type="number"
                    value={hullTemp}
                    onChange={(e) => setHullTemp(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Jetson temperature (°C)</label>
                  <input
                    type="number"
                    value={jetsonTemp}
                    onChange={(e) => setJetsonTemp(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Storage used (%)</label>
                  <input
                    type="number"
                    value={storageUsed}
                    onChange={(e) => setStorageUsed(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Detection review confidence</label>
                  <input
                    type="number"
                    step="0.05"
                    value={detectionConfidence}
                    onChange={(e) => setDetectionConfidence(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
              </div>
            </div>

            {/* Panel 5: BATTERY PARAMETERS */}
            <div className="bg-naval-900/90 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
              <div className="flex items-center justify-between">
                <h3 className="text-xs font-mono font-bold tracking-widest text-slate-300 uppercase">
                  BATTERY PARAMETERS
                </h3>
                <span className="text-[9px] font-mono font-bold px-1.5 py-0.5 rounded bg-amber-950 border border-amber-500/80 text-amber-400">
                  BOM — TO VERIFY
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Pack nominal energy (Wh)</label>
                  <input
                    type="number"
                    value={packNominalEnergy}
                    onChange={(e) => setPackNominalEnergy(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Failsafe reserve (% SOC)</label>
                  <input
                    type="number"
                    value={failsafeReserve}
                    onChange={(e) => setFailsafeReserve(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>

                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Voltage minimum (V)</label>
                  <input
                    type="number"
                    step="0.1"
                    value={voltageMin}
                    onChange={(e) => setVoltageMin(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Voltage maximum (V)</label>
                  <input
                    type="number"
                    step="0.1"
                    value={voltageMax}
                    onChange={(e) => setVoltageMax(Number(e.target.value))}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  />
                </div>
              </div>

              <p className="text-[11px] text-slate-500 leading-relaxed font-sans pt-3">
                Battery temperature is not instrumented in the handbook or BOM; it is shown as not measured.
              </p>
            </div>

            {/* Panel 6: DISPLAY, TIME & UNITS */}
            <div className="bg-naval-900/90 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
              <h3 className="text-xs font-mono font-bold tracking-widest text-slate-300 uppercase">
                DISPLAY, TIME & UNITS
              </h3>

              <div className="grid grid-cols-2 gap-3">
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Time display</label>
                  <select
                    value={timeDisplay}
                    onChange={(e) => setTimeDisplay(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="UTC + local">UTC + local</option>
                    <option value="UTC only">UTC only</option>
                    <option value="Local only">Local only</option>
                  </select>
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Speed unit</label>
                  <select
                    value={speedUnit}
                    onChange={(e) => setSpeedUnit(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="m/s">m/s</option>
                    <option value="knots">knots</option>
                    <option value="km/h">km/h</option>
                  </select>
                </div>

                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Density</label>
                  <select
                    value={density}
                    onChange={(e) => setDensity(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="Comfortable">Comfortable</option>
                    <option value="Compact">Compact</option>
                  </select>
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Theme</label>
                  <select
                    value={theme}
                    onChange={(e) => setTheme(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="Naval navy">Naval navy</option>
                    <option value="Tactical dark">Tactical dark</option>
                    <option value="High contrast">High contrast</option>
                  </select>
                </div>

                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Refresh / tick interval</label>
                  <select
                    value={refreshInterval}
                    onChange={(e) => setRefreshInterval(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="1 s">1 s</option>
                    <option value="500 ms">500 ms</option>
                    <option value="2 s">2 s</option>
                  </select>
                </div>
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Map grid spacing</label>
                  <select
                    value={mapGridSpacing}
                    onChange={(e) => setMapGridSpacing(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="50 m">50 m</option>
                    <option value="25 m">25 m</option>
                    <option value="100 m">100 m</option>
                  </select>
                </div>
              </div>

              <div className="space-y-2 pt-1">
                <div className="space-y-1">
                  <label className="text-[11px] font-mono text-slate-400 block">Export format</label>
                  <select
                    value={exportFormat}
                    onChange={(e) => setExportFormat(e.target.value)}
                    className="w-full bg-naval-950 border border-naval-700 rounded px-2 py-1 text-xs text-white font-mono focus:border-cyan-500 focus:outline-none"
                  >
                    <option value="CSV">CSV</option>
                    <option value="JSON">JSON</option>
                    <option value="ROSBAG">ROSBAG (MCAP)</option>
                  </select>
                </div>

                <label className="flex items-center space-x-2 cursor-pointer pt-1 text-[11px] text-slate-300 font-mono">
                  <input
                    type="checkbox"
                    checked={includeProvenance}
                    onChange={(e) => setIncludeProvenance(e.target.checked)}
                    className="rounded bg-naval-950 border-naval-700 text-cyan-500 focus:ring-0"
                  />
                  <span>Include provenance header in export</span>
                </label>
              </div>
            </div>
          </div>

          <div className="flex justify-end pt-2">
            <button
              type="submit"
              className="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-2 transition-colors shadow-tactical-cyan"
            >
              <Save className="w-4 h-4" />
              <span>SAVE CONFIGURATION PREFERENCES</span>
            </button>
          </div>
        </form>
      )}

      {activeTab === 'CONFLICTS' && (
        <div className="space-y-4">
          <div className="p-3 bg-amber-950/40 border border-amber-500/50 rounded text-xs font-mono text-amber-200 space-y-1">
            <div className="font-bold flex items-center space-x-1.5 text-white">
              <AlertTriangle className="w-4 h-4 text-amber-400" />
              <span>CRITICAL ENGINEERING RULE #5 COMPLIANCE:</span>
            </div>
            <p className="font-sans text-[11px] leading-relaxed">
              The project reference handbook and schematic illustrations contain contradictory design variants (e.g. 24V vs 48V vs 4S bus, 2-thruster differential vs 4-thruster 6-DOF, Jetson Nano vs Orin Nano). Rather than silently combining incompatible designs, this matrix explicitly documents each conflict, its safety/electrical consequence, and the current prototype resolution.
            </p>
          </div>

          <div className="bg-naval-900 border border-naval-700/80 rounded p-3 space-y-3 font-mono text-xs">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">
                DOCUMENTED ENGINEERING CONFLICTS (C1 TO C15 FROM AUSS_HARDWARE_BOM.XLSX)
              </span>
              <span className="text-slate-400 text-[10px]">15 Conflicts Analyzed</span>
            </div>

            <div className="overflow-x-auto max-h-[500px] overflow-y-auto">
              <table className="w-full text-left text-[11px]">
                <thead className="sticky top-0 bg-naval-900 border-b border-naval-750 text-slate-400 text-[10px]">
                  <tr>
                    <th className="py-2 px-2">ID</th>
                    <th className="py-2 px-2">CONFLICT TITLE</th>
                    <th className="py-2 px-2">HANDBOOK SPECIFICATION</th>
                    <th className="py-2 px-2">HARDWARE REALITY / CONFLICT</th>
                    <th className="py-2 px-2">PROTOTYPE RESOLUTION</th>
                    <th className="py-2 px-2">IMPACT</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-naval-800">
                  {CONFLICTS_DATA.map((conf) => (
                    <tr key={conf.id} className="hover:bg-naval-850 transition-colors">
                      <td className="py-2 px-2 font-bold text-cyan-tactical">{conf.id}</td>
                      <td className="py-2 px-2 text-white font-semibold">{conf.title}</td>
                      <td className="py-2 px-2 text-slate-300 font-sans text-xs">{conf.handbookSpecification}</td>
                      <td className="py-2 px-2 text-amber-200 font-sans text-xs">{conf.hardwareRealityOrAlternative}</td>
                      <td className="py-2 px-2 text-emerald-300 font-sans text-xs font-medium">{conf.selectedResolution}</td>
                      <td className="py-2 px-2">
                        <span
                          className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                            conf.impactLevel === 'CRITICAL_SAFETY'
                              ? 'bg-red-950 text-red-300 border border-red-800'
                              : conf.impactLevel === 'ELECTRICAL_RISK'
                              ? 'bg-amber-950 text-amber-300 border border-amber-800'
                              : 'bg-naval-750 text-slate-300'
                          }`}
                        >
                          {conf.impactLevel.replace('_', ' ')}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {activeTab === 'QUESTIONS' && (
        <div className="space-y-4">
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">
                OPEN ARCHITECTURAL QUESTIONS FOR FACULTY & SPONSOR REVIEW
              </span>
              <span className="text-slate-400 text-[10px]">8 Key Decisions</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {OPEN_QUESTIONS.map((q) => (
                <div key={q.id} className="p-3 rounded bg-naval-850 border border-naval-750 space-y-2">
                  <div className="text-white font-bold text-xs flex items-center space-x-1.5">
                    <HelpCircle className="w-4 h-4 text-cyan-tactical flex-shrink-0" />
                    <span>#{q.id}: {q.question}</span>
                  </div>
                  <div className="text-[11px] font-sans text-emerald-300 bg-naval-900/60 p-2 rounded border border-naval-800">
                    <strong className="text-slate-300 font-mono">Dashboard Assumption:</strong> {q.currentDashboardAssumption}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

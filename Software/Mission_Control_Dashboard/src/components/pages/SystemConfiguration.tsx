import React, { useState } from 'react';
import {
  Settings,
  Sliders,
  AlertTriangle,
  Cpu,
  Layers,
  Save,
  CheckCircle2,
  Clock,
  Radio,
  HelpCircle,
  ShieldCheck,
  Zap,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { useAuth, OperatorRole } from '../../context/AuthContext';
import { CONFLICTS_DATA, OPEN_QUESTIONS } from '../../data/conflictsData';

export const SystemConfiguration: React.FC = () => {
  const {
    operatingMode,
    setOperatingMode,
    simulationSpeed,
    setSimulationSpeed,
  } = useTelemetry();

  const { currentOperator, setOperatorRole } = useAuth();

  const [activeTab, setActiveTab] = useState<'DECISIONS' | 'DISPLAY' | 'SENSORS' | 'API' | 'ROLES'>('DECISIONS');

  // Display settings state
  const [coordFormat, setCoordFormat] = useState<'DECIMAL_DEGREES' | 'DEGREES_MINUTES'>('DECIMAL_DEGREES');
  const [telemetryRateHz, setTelemetryRateHz] = useState<number>(1);
  const [apiEndpoint, setApiEndpoint] = useState<string>('http://localhost:8000/api/v1/telemetry');
  const [wsEndpoint, setWsEndpoint] = useState<string>('ws://localhost:8000/ws/telemetry');

  // Selected battery architecture
  const [selectedVoltageStandard, setSelectedVoltageStandard] = useState<'4S_14.4V' | '24V_INDUSTRIAL' | '48V_LEGACY'>('4S_14.4V');
  const [selectedThrusterModel, setSelectedThrusterModel] = useState<'2_THRUST_DIFF' | '4_THRUST_6DOF'>('2_THRUST_DIFF');

  // Saved notification
  const [savedNotice, setSavedNotice] = useState<string | null>(null);

  const handleSaveSettings = (e: React.FormEvent) => {
    e.preventDefault();
    setSavedNotice('System configuration preferences saved.');
    setTimeout(() => setSavedNotice(null), 3000);
  };

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Settings className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              SYSTEM CONFIGURATION & ENGINEERING DECISIONS REGISTRY
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Rule 5 Compliant Architecture • 15 Documented Conflicts (C1–C15) • Open Questions Matrix
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <span className="px-2.5 py-1 rounded bg-naval-950 text-cyan-tactical border border-naval-750 font-mono text-xs">
            VEHICLE ID: AUSS-AUV-01
          </span>
        </div>
      </div>

      {savedNotice && (
        <div className="p-2.5 rounded bg-emerald-950 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 flex-shrink-0" />
          <span>{savedNotice}</span>
        </div>
      )}

      {/* Tabs */}
      <div className="flex flex-wrap gap-1 bg-naval-950 p-1 rounded border border-naval-750 font-mono text-xs">
        <button
          onClick={() => setActiveTab('DECISIONS')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'DECISIONS' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <AlertTriangle className="w-3.5 h-3.5" />
          <span>1. CONFLICTS & OPEN QUESTIONS (RULE 5)</span>
        </button>

        <button
          onClick={() => setActiveTab('DISPLAY')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'DISPLAY' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Sliders className="w-3.5 h-3.5" />
          <span>2. OPERATING MODE & PREFERENCES</span>
        </button>

        <button
          onClick={() => setActiveTab('SENSORS')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'SENSORS' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Zap className="w-3.5 h-3.5" />
          <span>3. HARDWARE ARCHITECTURE SELECTION</span>
        </button>

        <button
          onClick={() => setActiveTab('API')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'API' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Radio className="w-3.5 h-3.5" />
          <span>4. API & ROS 2 BRIDGE ENDPOINTS</span>
        </button>

        <button
          onClick={() => setActiveTab('ROLES')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'ROLES' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <ShieldCheck className="w-3.5 h-3.5" />
          <span>5. OPERATOR ROLES & ACCESS</span>
        </button>
      </div>

      {/* TAB 1: CONFLICTS & UNRESOLVED DECISIONS (RULE 5 MANDATE) */}
      {activeTab === 'DECISIONS' && (
        <div className="space-y-4">
          {/* Rule 5 Notice Banner */}
          <div className="p-3 bg-amber-950/40 border border-amber-500/50 rounded-lg text-xs font-mono text-amber-200 space-y-1">
            <div className="font-bold flex items-center space-x-1.5 text-white">
              <AlertTriangle className="w-4 h-4 text-amber-400" />
              <span>CRITICAL ENGINEERING RULE #5 COMPLIANCE:</span>
            </div>
            <p className="font-sans text-[11px] leading-relaxed">
              The project reference handbook and schematic illustrations contain contradictory design variants (e.g. 24V vs 48V vs 4S bus, 2-thruster differential vs 4-thruster 6-DOF, Jetson Nano vs Orin Nano). Rather than silently combining incompatible designs, this matrix explicitly documents each conflict, its safety/electrical consequence, and the current prototype resolution.
            </p>
          </div>

          {/* 15 Conflicts Table */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 shadow-md font-mono text-xs">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">
                DOCUMENTED ENGINEERING CONFLICTS (C1 TO C15 FROM AUSS_HARDWARE_BOM.XLSX)
              </span>
              <span className="text-slate-400 text-[10px]">15 Conflicts Analyzed</span>
            </div>

            <div className="overflow-x-auto max-h-96 overflow-y-auto">
              <table className="w-full text-left text-[11px]">
                <thead className="sticky top-0 bg-naval-900 border-b border-naval-750 text-slate-400 text-[10px]">
                  <tr>
                    <th className="py-2 px-1.5">ID</th>
                    <th className="py-2 px-1.5">CONFLICT TITLE</th>
                    <th className="py-2 px-1.5">HANDBOOK SPECIFICATION</th>
                    <th className="py-2 px-1.5">HARDWARE REALITY / CONFLICT</th>
                    <th className="py-2 px-1.5">PROTOTYPE RESOLUTION</th>
                    <th className="py-2 px-1.5">IMPACT</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-naval-800">
                  {CONFLICTS_DATA.map((conf) => (
                    <tr key={conf.id} className="hover:bg-naval-850 transition-colors">
                      <td className="py-2 px-1.5 font-bold text-cyan-tactical">{conf.id}</td>
                      <td className="py-2 px-1.5 text-white font-semibold">{conf.title}</td>
                      <td className="py-2 px-1.5 text-slate-300 font-sans text-xs">{conf.handbookSpecification}</td>
                      <td className="py-2 px-1.5 text-amber-200 font-sans text-xs">{conf.hardwareRealityOrAlternative}</td>
                      <td className="py-2 px-1.5 text-emerald-300 font-sans text-xs font-medium">{conf.selectedResolution}</td>
                      <td className="py-2 px-1.5">
                        <span className={`px-1.5 py-0.2 rounded text-[9px] font-bold ${
                          conf.impactLevel === 'CRITICAL_SAFETY'
                            ? 'bg-red-950 text-red-300 border border-red-800'
                            : conf.impactLevel === 'ELECTRICAL_RISK'
                            ? 'bg-amber-950 text-amber-300 border border-amber-800'
                            : 'bg-naval-750 text-slate-300'
                        }`}>
                          {conf.impactLevel.replace('_', ' ')}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* 8 Open Questions */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 shadow-md font-mono text-xs">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">
                OPEN QUESTIONS FOR FACULTY & SPONSOR REVIEW (FROM BOM AUDIT)
              </span>
              <span className="text-slate-400 text-[10px]">8 Architectural Questions</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {OPEN_QUESTIONS.map((q) => (
                <div key={q.id} className="p-3 rounded bg-naval-850 border border-naval-750 space-y-1.5">
                  <div className="text-white font-bold text-xs flex items-center space-x-1.5">
                    <HelpCircle className="w-4 h-4 text-cyan-tactical flex-shrink-0" />
                    <span>#{q.id}: {q.question}</span>
                  </div>
                  <div className="text-[11px] font-sans text-emerald-300">
                    <strong>Dashboard Assumption:</strong> {q.currentDashboardAssumption}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: OPERATING MODE & DISPLAY PREFERENCES */}
      {activeTab === 'DISPLAY' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <form onSubmit={handleSaveSettings} className="space-y-4">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
              OPERATIONAL DISPLAY & SIMULATION PREFERENCES
            </h3>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-2">
                <label className="text-slate-300 block font-bold text-[11px]">Primary Operating Mode:</label>
                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={() => setOperatingMode('SIMULATION')}
                    className={`p-2 rounded text-xs font-bold border transition-colors ${
                      operatingMode === 'SIMULATION'
                        ? 'bg-amber-600 text-white border-amber-400 shadow-tactical-amber'
                        : 'bg-naval-950 text-slate-400 border-naval-700'
                    }`}
                  >
                    SIMULATION MODE
                  </button>
                  <button
                    type="button"
                    onClick={() => setOperatingMode('LIVE_HARDWARE')}
                    className={`p-2 rounded text-xs font-bold border transition-colors ${
                      operatingMode === 'LIVE_HARDWARE'
                        ? 'bg-emerald-600 text-white border-emerald-400 shadow-tactical-green'
                        : 'bg-naval-950 text-slate-400 border-naval-700'
                    }`}
                  >
                    LIVE HARDWARE
                  </button>
                </div>
                <div className="text-[10px] text-slate-400">
                  Simulation mode uses deterministic sensor dataset. Live hardware connects via micro-ROS.
                </div>
              </div>

              <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-2">
                <label className="text-slate-300 block font-bold text-[11px]">Simulation Speed Multiplier:</label>
                <div className="grid grid-cols-3 gap-2">
                  {[1, 2, 5].map((spd) => (
                    <button
                      key={spd}
                      type="button"
                      onClick={() => setSimulationSpeed(spd)}
                      className={`p-2 rounded text-xs font-bold border transition-colors ${
                        simulationSpeed === spd
                          ? 'bg-cyan-600 text-white border-cyan-400'
                          : 'bg-naval-950 text-slate-400 border-naval-700'
                      }`}
                    >
                      {spd}x REALTIME
                    </button>
                  ))}
                </div>
                <div className="text-[10px] text-slate-400">Controls hydrodynamic and battery drain simulation rate.</div>
              </div>

              <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-2">
                <label className="text-slate-300 block font-bold text-[11px]">Geographic Coordinate Format:</label>
                <select
                  value={coordFormat}
                  onChange={(e) => setCoordFormat(e.target.value as any)}
                  className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-white"
                >
                  <option value="DECIMAL_DEGREES">Decimal Degrees (e.g. 12.97160° N)</option>
                  <option value="DEGREES_MINUTES">Degrees & Decimal Minutes (e.g. 12° 58.296' N)</option>
                </select>
              </div>

              <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-2">
                <label className="text-slate-300 block font-bold text-[11px]">Telemetry Ingestion Polling Rate:</label>
                <select
                  value={telemetryRateHz}
                  onChange={(e) => setTelemetryRateHz(Number(e.target.value))}
                  className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-white"
                >
                  <option value={1}>1.0 Hz (1000 ms - Standard Defense Refresh)</option>
                  <option value={2}>2.0 Hz (500 ms - High Rate)</option>
                  <option value={5}>5.0 Hz (200 ms - High Speed Tracking)</option>
                </select>
              </div>
            </div>

            <div className="flex justify-end pt-2">
              <button
                type="submit"
                className="px-4 py-2 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs shadow-tactical-cyan"
              >
                SAVE DISPLAY PREFERENCES
              </button>
            </div>
          </form>
        </div>
      )}

      {/* TAB 3: HARDWARE ARCHITECTURE SELECTION */}
      {activeTab === 'SENSORS' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
            HARDWARE ARCHITECTURAL SELECTION (ACTIVE ELECTRICAL SELECTION)
          </h3>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-2">
              <label className="text-slate-300 block font-bold text-[11px]">Battery Bus Architecture (Rule 3):</label>
              <div className="space-y-2">
                <button
                  type="button"
                  onClick={() => setSelectedVoltageStandard('4S_14.4V')}
                  className={`w-full p-2.5 rounded text-left border ${
                    selectedVoltageStandard === '4S_14.4V'
                      ? 'bg-naval-750 border-emerald-400 text-emerald-300 font-bold'
                      : 'bg-naval-950 border-naval-700 text-slate-400'
                  }`}
                >
                  <div>4S Li-ion (14.4V Nom / 16.8V Max) [SELECTED]</div>
                  <div className="text-[10px] text-slate-400 font-sans mt-0.5">
                    Safe for Blue Robotics T200 thruster 20V ceiling. Highly efficient, lowest conversion loss.
                  </div>
                </button>

                <button
                  type="button"
                  onClick={() => setSelectedVoltageStandard('24V_INDUSTRIAL')}
                  className={`w-full p-2.5 rounded text-left border ${
                    selectedVoltageStandard === '24V_INDUSTRIAL'
                      ? 'bg-naval-750 border-cyan-400 text-cyan-200 font-bold'
                      : 'bg-naval-950 border-naval-700 text-slate-400'
                  }`}
                >
                  <div>24V Industrial (Reference Image 2 Alternative)</div>
                  <div className="text-[10px] text-slate-400 font-sans mt-0.5">
                    Requires dedicated buck down-conversion to 16V for T200 thrusters.
                  </div>
                </button>

                <button
                  type="button"
                  onClick={() => setSelectedVoltageStandard('48V_LEGACY')}
                  className={`w-full p-2.5 rounded text-left border ${
                    selectedVoltageStandard === '48V_LEGACY'
                      ? 'bg-naval-750 border-cyan-400 text-cyan-200 font-bold'
                      : 'bg-naval-950 border-naval-700 text-slate-400'
                  }`}
                >
                  <div>48V High-Voltage (Reference Image 1 & 3 Alternative)</div>
                  <div className="text-[10px] text-slate-400 font-sans mt-0.5">
                    Requires 120W 48V-&gt;12V heavy buck stage. Preserved as conceptual alternative.
                  </div>
                </button>
              </div>
            </div>

            <div className="bg-naval-850 p-3 rounded border border-naval-750 space-y-2">
              <label className="text-slate-300 block font-bold text-[11px]">Propulsion Arrangement (Rule 4):</label>
              <div className="space-y-2">
                <button
                  type="button"
                  onClick={() => setSelectedThrusterModel('2_THRUST_DIFF')}
                  className={`w-full p-2.5 rounded text-left border ${
                    selectedThrusterModel === '2_THRUST_DIFF'
                      ? 'bg-naval-750 border-emerald-400 text-emerald-300 font-bold'
                      : 'bg-naval-950 border-naval-700 text-slate-400'
                  }`}
                >
                  <div>2-Thruster Differential Drive + VBE [HANDBOOK §4.3]</div>
                  <div className="text-[10px] text-slate-400 font-sans mt-0.5">
                    Dual horizontal T200s control Surge + Yaw with zero-radius pivot. Depth controlled by Variable Ballast.
                  </div>
                </button>

                <button
                  type="button"
                  onClick={() => setSelectedThrusterModel('4_THRUST_6DOF')}
                  className={`w-full p-2.5 rounded text-left border ${
                    selectedThrusterModel === '4_THRUST_6DOF'
                      ? 'bg-naval-750 border-cyan-400 text-cyan-200 font-bold'
                      : 'bg-naval-950 border-naval-700 text-slate-400'
                  }`}
                >
                  <div>4-Thruster 6-DOF Vector Configuration [REF IMAGE 2 & 3]</div>
                  <div className="text-[10px] text-slate-400 font-sans mt-0.5">
                    M1-M4 vectoring (2 Horizontal + 2 Vertical) for active 6-DOF hover.
                  </div>
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: API & ROS 2 BRIDGE ENDPOINTS */}
      {activeTab === 'API' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
            REST API & WEBSOCKET BRIDGE CONFIGURATION
          </h3>

          <div className="space-y-3">
            <div>
              <label className="text-slate-300 block mb-1">FastAPI Telemetry Ingestion HTTP Endpoint:</label>
              <input
                type="text"
                value={apiEndpoint}
                onChange={(e) => setApiEndpoint(e.target.value)}
                className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-cyan-tactical"
              />
            </div>

            <div>
              <label className="text-slate-300 block mb-1">Live WebSocket Telemetry Stream URI:</label>
              <input
                type="text"
                value={wsEndpoint}
                onChange={(e) => setWsEndpoint(e.target.value)}
                className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-cyan-tactical"
              />
            </div>

            <div className="p-3 bg-naval-950 rounded border border-naval-750 text-slate-400 text-[11px] space-y-1">
              <span className="text-white font-bold block">Future Hardware Integration Pathway (§9.1):</span>
              <div>• To connect real physical hardware, run the ROS 2 Humble bridge daemon on the Jetson Orin Nano.</div>
              <div>• The bridge subscribes to /auss/imu, /auss/dvl_odom, and /auss/depth_odom and streams JSON over WebSocket.</div>
              <div>• Switching the top bar to LIVE HARDWARE will immediately ingest live subsea telemetry without fabricating zero or fake values.</div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 5: OPERATOR ROLES & ACCESS */}
      {activeTab === 'ROLES' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
            ROLE-BASED ACCESS CONTROL (DEMO CREDENTIALS)
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {[
              {
                role: 'COMMAND_OFFICER',
                name: 'Capt. Saptarshi Majumder',
                perms: 'Full mission pause/abort, critical alarm acknowledgment, SATCOM ACK origination',
              },
              {
                role: 'SYSTEMS_ENGINEER',
                name: 'Lt. Commander A. Sen',
                perms: 'Hardware configuration, EKF threshold tuning, low-battery failsafe triggering',
              },
              {
                role: 'SURVEILLANCE_ANALYST',
                name: 'Sub-Lt. K. Varma',
                perms: 'AI threat contact classification, bounding box confirmation, video recording',
              },
              {
                role: 'OBSERVER',
                name: 'Academic Faculty Evaluator',
                perms: 'Read-only viewing of dashboard, map, charts, and engineering document library',
              },
            ].map((usr) => (
              <div
                key={usr.role}
                className={`p-3 rounded-lg border space-y-1.5 transition-colors ${
                  currentOperator.role === usr.role
                    ? 'bg-naval-750 border-cyan-400 text-white'
                    : 'bg-naval-850 border-naval-750 text-slate-400'
                }`}
              >
                <div className="flex justify-between items-center">
                  <span className="font-bold text-xs text-cyan-300">{usr.role.replace('_', ' ')}</span>
                  {currentOperator.role === usr.role && (
                    <span className="text-[10px] text-emerald-400 font-bold">ACTIVE ROLE</span>
                  )}
                </div>
                <div className="text-white text-xs">{usr.name}</div>
                <div className="text-[10px] text-slate-300 font-sans leading-snug">{usr.perms}</div>
                <button
                  onClick={() => setOperatorRole(usr.role as OperatorRole)}
                  className="mt-2 px-2.5 py-1 rounded bg-naval-950 hover:bg-naval-900 border border-naval-700 text-cyan-tactical text-[10px] font-bold"
                >
                  SWITCH TO THIS PROFILE
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

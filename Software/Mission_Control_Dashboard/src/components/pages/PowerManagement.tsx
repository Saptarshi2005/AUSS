import React, { useState } from 'react';
import {
  BatteryCharging,
  BatteryMedium,
  Zap,
  Clock,
  Thermometer,
  ShieldAlert,
  Play,
  RotateCcw,
  CheckCircle2,
  AlertTriangle,
  ArrowRight,
  Radio,
  Sliders,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  BarChart,
  Bar,
  Cell,
} from 'recharts';

export const PowerManagement: React.FC = () => {
  const {
    power,
    failsafeState,
    triggerLowBatteryFailsafe,
    resetFailsafeToNominal,
    sendMockSatcomAck,
    telemetryHistory,
  } = useTelemetry();

  const [failsafeThresholdPct, setFailsafeThresholdPct] = useState<number>(20);
  const [showConfigModal, setShowConfigModal] = useState<boolean>(false);

  // Subsystem loads breakdown data per AUSS_Hardware_BOM.xlsx Power_Budget sheet
  const subsystemPowerBreakdown = [
    { name: 'Propulsion (2x T200)', power: 20.0, category: 'Actuation', color: '#00f0ff' },
    { name: 'Jetson Orin Nano', power: 12.0, category: 'Computing', color: '#10b981' },
    { name: 'Omniscan 450 SS', power: 10.0, category: 'Sensors', color: '#c084fc' },
    { name: 'Lumen Lights (30%)', power: 9.0, category: 'Lighting', color: '#f59e0b' },
    { name: 'Ping360 Sonar', power: 5.0, category: 'Sensors', color: '#38bdf8' },
    { name: 'Water Linked DVL A50', power: 4.0, category: 'Navigation', color: '#34d399' },
    { name: '5-Port GbE Switch', power: 1.5, category: 'Network', color: '#94a3b8' },
    { name: 'exploreHD Camera', power: 1.25, category: 'Imaging', color: '#f43f5e' },
    { name: 'Modem-M64 Acoustic', power: 1.0, category: 'Comms', color: '#60a5fa' },
    { name: 'VBE Ballast Pump', power: 1.0, category: 'Buoyancy', color: '#a78bfa' },
    { name: 'Teensy 4.1 Controller', power: 0.6, category: 'Computing', color: '#fbbf24' },
    { name: 'RockBLOCK SATCOM', power: 0.25, category: 'Comms', color: '#e879f9' },
    { name: 'VN-100 IMU', power: 0.22, category: 'Navigation', color: '#4ade80' },
    { name: 'Bar30 Pressure', power: 0.05, category: 'Navigation', color: '#2dd4bf' },
  ];

  // State Machine Step status
  const steps = [
    { id: 'ST_NOMINAL', name: '1. NOMINAL', desc: 'Normal autonomous surveillance under Jetson trajectory commands (SOC > 20%)' },
    { id: 'ST_LOW_BATT_ASCENT', name: '2. LOW BATT ASCENT', desc: 'Failsafe latched at SOC <= 20%. Ballast blown, positive ascent' },
    { id: 'ST_SATCOM_TX', name: '3. SATCOM TX', desc: 'Vehicle surfaced. Waterline probe dry for 2s. Mobile-Originated Alert (Table 9.1) burst' },
    { id: 'ST_AWAIT_ACK', name: '4. AWAIT ACK', desc: 'Station-keeping on surface. 120s retry interval, max 6 attempts (12 min bounded hold)' },
    { id: 'ST_DOCK_TRANSIT', name: '5. DOCK TRANSIT', desc: 'Mobile-Terminated ACK received (0x81). Dive and navigate to seabed dock #101' },
    { id: 'ST_CHARGING', name: '6. WPT CHARGING', desc: 'Coupled to subsea inductive dock. LCC-LCC Resonant WPT transfer active' },
  ];

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <BatteryCharging className="w-5 h-5 text-emerald-400" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              POWER & BATTERY MANAGEMENT — 4S10P LI-ION SYSTEM
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Architecture: 4S10P Samsung INR18650-35E (14.4V nom, 504 Wh) • Daly 60A Smart BMS • Handbook §3.5 & §4.7
          </p>
        </div>

        <div className="flex items-center space-x-2">
          {failsafeState === 'ST_NOMINAL' ? (
            <button
              onClick={triggerLowBatteryFailsafe}
              className="px-3 py-1.5 rounded bg-red-600 hover:bg-red-500 text-white font-mono font-bold text-xs flex items-center space-x-1.5 transition-colors shadow-tactical-red"
            >
              <AlertTriangle className="w-3.5 h-3.5" />
              <span>TEST LOW-BATT FAILSAFE (§4.7)</span>
            </button>
          ) : (
            <button
              onClick={resetFailsafeToNominal}
              className="px-3 py-1.5 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/40 font-mono font-bold text-xs flex items-center space-x-1.5 transition-colors"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>RESET FAILSAFE TO NOMINAL</span>
            </button>
          )}
        </div>
      </div>

      {/* TOP POWER GAUGES */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2">
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 font-mono">
          <div className="text-[10px] text-slate-400">STATE OF CHARGE (SOC)</div>
          <div className={`text-2xl font-bold mt-1 ${power.socPct <= 20 ? 'text-red-400 animate-pulse' : 'text-emerald-400'}`}>
            {power.socPct.toFixed(1)}%
          </div>
          <div className="text-[10px] text-slate-400 mt-1">Reserve Limit: {failsafeThresholdPct}%</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 font-mono">
          <div className="text-[10px] text-slate-400">PACK VOLTAGE</div>
          <div className="text-2xl font-bold text-white mt-1">
            {power.packVoltageV.toFixed(2)} V
          </div>
          <div className="text-[10px] text-slate-400 mt-1">Nominal: 14.4 V (4S)</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 font-mono">
          <div className="text-[10px] text-slate-400">AGGREGATE CURRENT</div>
          <div className={`text-2xl font-bold mt-1 ${power.currentDrawA < 0 ? 'text-purple-400' : 'text-cyan-tactical'}`}>
            {power.currentDrawA.toFixed(2)} A
          </div>
          <div className="text-[10px] text-slate-400 mt-1">{power.currentDrawA < 0 ? 'WPT Charging' : 'Discharging'}</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 font-mono">
          <div className="text-[10px] text-slate-400">TOTAL POWER DRAW</div>
          <div className="text-2xl font-bold text-amber-400 mt-1">
            {power.powerDrawWatts.toFixed(1)} W
          </div>
          <div className="text-[10px] text-slate-400 mt-1">Hotel: 51W + Motors: 20W</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 font-mono">
          <div className="text-[10px] text-slate-400">REMAINING ENERGY</div>
          <div className="text-2xl font-bold text-white mt-1">
            {power.remainingEnergyWh.toFixed(1)} Wh
          </div>
          <div className="text-[10px] text-slate-400 mt-1">Capacity: 504 Wh (35Ah)</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 font-mono">
          <div className="text-[10px] text-slate-400">CRUISE ENDURANCE</div>
          <div className="text-2xl font-bold text-white mt-1">
            {power.estimatedEnduranceHours.toFixed(1)} hrs
          </div>
          <div className="text-[10px] text-emerald-400 mt-1">Usable: 403 Wh</div>
        </div>
      </div>

      {/* INTERACTIVE FAILSAFE STATE MACHINE TIMELINE (Handbook §4.7 / Table 4.1) */}
      <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 shadow-md space-y-3">
        <div className="flex items-center justify-between border-b border-naval-750 pb-2">
          <div className="flex items-center space-x-2">
            <ShieldAlert className="w-5 h-5 text-cyan-tactical" />
            <h3 className="font-mono font-bold text-xs tracking-wider text-white">
              LOW-BATTERY FAILSAFE STATE MACHINE & SATELLITE HANDOVER TIMELINE (§4.7 / Table 4.1)
            </h3>
          </div>
          <span className="font-mono text-xs text-amber-400 font-bold">
            CURRENT STATE: {failsafeState}
          </span>
        </div>

        {/* State Machine Flow Diagram */}
        <div className="grid grid-cols-1 md:grid-cols-6 gap-2 pt-1">
          {steps.map((st, idx) => {
            const isCurrent = failsafeState === st.id;
            const isPassed = steps.findIndex(s => s.id === failsafeState) > idx;

            return (
              <div
                key={st.id}
                className={`p-3 rounded-lg border text-xs font-mono transition-all relative ${
                  isCurrent
                    ? 'bg-naval-750 border-cyan-400 shadow-tactical-cyan text-white'
                    : isPassed
                    ? 'bg-naval-950/80 border-emerald-500/50 text-emerald-300'
                    : 'bg-naval-950/40 border-naval-800 text-slate-500'
                }`}
              >
                <div className="flex items-center justify-between mb-1">
                  <span className="font-bold text-[11px]">{st.name}</span>
                  {isPassed ? (
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                  ) : isCurrent ? (
                    <span className="w-2 h-2 rounded-full bg-cyan-400 animate-ping" />
                  ) : null}
                </div>
                <p className="text-[10px] font-sans text-slate-300 leading-snug">
                  {st.desc}
                </p>
              </div>
            );
          })}
        </div>

        {/* Interactive Failsafe Control Deck if In Failsafe Mode */}
        {failsafeState !== 'ST_NOMINAL' && (
          <div className="p-3 bg-naval-950 rounded-lg border border-cyan-500/40 space-y-2 mt-2">
            <div className="flex items-center justify-between text-xs font-mono">
              <span className="text-cyan-tactical font-bold">GROUND COMMAND SATCOM ACKNOWLEDGEMENT CONSOLE (§9.3):</span>
              <span className="text-amber-300 text-[11px]">Surface Hold Gate: 12-minute window</span>
            </div>
            <p className="text-[11px] text-slate-300 font-sans">
              The AUSS is currently surfaced awaiting command disposition. Select a response to issue the Mobile-Terminated Acknowledgement (Type 0x81) to release the submarine to dive:
            </p>
            <div className="flex flex-wrap gap-2 pt-1 font-mono text-xs">
              <button
                onClick={() => sendMockSatcomAck(0x00)}
                className="px-3 py-1.5 rounded bg-emerald-600 hover:bg-emerald-500 text-white font-bold transition-colors shadow-tactical-green"
              >
                DISPOSITION 0x00: PROCEED TO SEABED DOCK #101
              </button>
              <button
                onClick={() => sendMockSatcomAck(0x01)}
                className="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold transition-colors"
              >
                DISPOSITION 0x01: REDIRECT TO ALTERNATE DOCK #102
              </button>
              <button
                onClick={() => sendMockSatcomAck(0x02)}
                className="px-3 py-1.5 rounded bg-amber-600 hover:bg-amber-500 text-white font-bold transition-colors"
              >
                DISPOSITION 0x02: HOLD ON SURFACE FOR NAVAL RECOVERY
              </button>
            </div>
          </div>
        )}
      </div>

      {/* LOWER SECTION: Subsystem Power Breakdown & Cell Voltages */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Left: Subsystem Power Consumption Bar Chart (8 cols) */}
        <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
          <div className="flex items-center justify-between mb-2">
            <div className="flex items-center space-x-2">
              <Zap className="w-4 h-4 text-cyan-tactical" />
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">
                INDIVIDUAL SUBSYSTEM POWER DRAW (WATTS) — AUSS POWER BUDGET
              </h3>
            </div>
            <span className="text-[10px] font-mono text-slate-400">Total Measured Load: 70.87 W</span>
          </div>

          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={subsystemPowerBreakdown} layout="vertical" margin={{ left: 80, right: 20 }}>
                <XAxis type="number" stroke="#64748b" fontSize={10} tickLine={false} unit="W" />
                <YAxis dataKey="name" type="category" stroke="#94a3b8" fontSize={10} tickLine={false} width={130} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e3056', fontSize: '11px', fontFamily: 'monospace' }}
                  formatter={(val: number) => [`${val} Watts`, 'Power Draw']}
                />
                <Bar dataKey="power" radius={[0, 4, 4, 0]}>
                  {subsystemPowerBreakdown.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Right: Cell Monitoring & BMS Status (4 cols) */}
        <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
          <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5 flex items-center space-x-2">
            <Thermometer className="w-4 h-4 text-emerald-400" />
            <span>CELL VOLTAGES & BMS HEALTH</span>
          </h3>

          <div className="space-y-2">
            {power.cellVoltages.map((volts, idx) => (
              <div key={idx} className="p-2 rounded bg-naval-850 border border-naval-750 flex justify-between items-center">
                <span className="text-slate-300">Cell #{idx + 1} (Samsung 35E):</span>
                <span className="text-white font-bold">{volts.toFixed(2)} V</span>
                <span className="text-[10px] text-emerald-400">BALANCED</span>
              </div>
            ))}
          </div>

          <div className="p-2.5 rounded bg-naval-950 border border-naval-750 space-y-1 text-[11px] text-slate-300">
            <div className="text-cyan-tactical font-semibold">BMS Configuration:</div>
            <div>• Daly 4S 14.8V 60A Continuous</div>
            <div>• Cutoff High: 4.25 V / Low: 2.80 V</div>
            <div>• Pack Temperature: {power.bmsTemperatureC.toFixed(1)}°C</div>
            <div>• Short-Circuit Protection: Active (&lt; 250 μs)</div>
          </div>
        </div>
      </div>
    </div>
  );
};

import React, { useState } from 'react';
import {
  BatteryCharging,
  Zap,
  Activity,
  AlertTriangle,
  Layers,
  CheckCircle2,
  HelpCircle,
  Clock,
  TrendingDown,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';

export const BatteryPower: React.FC = () => {
  const { power, telemetryHistory } = useTelemetry();

  // Cell series balance (4S10P configuration)
  const cellVoltages = [
    { group: 'Group 1 (S1)', voltage: 4.04, health: 'OK' },
    { group: 'Group 2 (S2)', voltage: 4.03, health: 'OK' },
    { group: 'Group 3 (S3)', voltage: 4.05, health: 'OK' },
    { group: 'Group 4 (S4)', voltage: 4.04, health: 'OK' },
  ];

  // Subsystem power distribution
  const subsystemLoads = [
    { name: 'Propulsion (2× BlueRobotics T200 BLDC)', powerW: 38.0, currentA: 2.35, bus: '16V Raw Bus' },
    { name: 'NVIDIA Jetson Orin Nano (Edge AI + ROS 2)', powerW: 15.0, currentA: 1.25, bus: '12V Regulated' },
    { name: 'Payload Sonar (BluePrint FLS M750d)', powerW: 8.5, currentA: 0.70, bus: '12V Regulated' },
    { name: 'Avionics & Sensors (Teensy 4.1, VN-100, DVL)', powerW: 4.3, currentA: 0.86, bus: '5V Regulated' },
  ];

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <BatteryCharging className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              12 · BATTERY DIAGNOSTICS & POWER DISTRIBUTION
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950 border border-purple-500/80 text-purple-300">
              SIMULATED TELEMETRY
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            4S10P Samsung INR18650-35E Li-Ion Array · 504 Wh Nominal · 14.8V Nominal Bus (Handbook §4.3 & BOM)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded bg-amber-950 border border-amber-500 text-amber-400">
            BOM — TO VERIFY (CONFLICT C1)
          </span>
        </div>
      </div>

      {/* Top 4 Metrics Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">STATE OF CHARGE (SOC)</div>
          <div className="text-2xl font-bold text-cyan-tactical mt-1">{power.soc.toFixed(1)}%</div>
          <div className="text-[10px] text-emerald-400 flex items-center space-x-1 mt-0.5">
            <span>● DISCHARGING</span>
            <span className="text-slate-500">· Cutoff: 20%</span>
          </div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">PACK VOLTAGE</div>
          <div className="text-2xl font-bold text-white mt-1">{power.voltage.toFixed(2)} V</div>
          <div className="text-[10px] text-slate-500 mt-0.5">Min: 12.0 V · Max: 16.8 V</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">TOTAL POWER DRAW</div>
          <div className="text-2xl font-bold text-purple-300 mt-1">{power.powerW.toFixed(1)} W</div>
          <div className="text-[10px] text-slate-500 mt-0.5">Current: {power.current.toFixed(2)} A</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">ESTIMATED ENDURANCE</div>
          <div className="text-2xl font-bold text-emerald-400 mt-1">{power.enduranceHours.toFixed(1)} h</div>
          <div className="text-[10px] text-slate-500 mt-0.5">to 20% reserve (provisional)</div>
        </div>
      </div>

      {/* Main Grid: Cell Groups Balance & Subsystem Loads */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Cell Voltages & Balance (Left 50%) */}
        <div className="lg:col-span-6 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">4S CELL GROUP VOLTAGE BALANCE</span>
            <span className="text-[10px] text-emerald-400">ΔV: 0.02 V (HEALTHY)</span>
          </div>

          <div className="grid grid-cols-2 gap-3">
            {cellVoltages.map((c) => (
              <div key={c.group} className="bg-naval-950 p-3 rounded border border-naval-800 space-y-1.5">
                <div className="flex justify-between text-slate-400 text-[11px]">
                  <span>{c.group}</span>
                  <span className="text-emerald-400 text-[10px] font-bold">{c.health}</span>
                </div>
                <div className="text-lg font-bold text-white">{c.voltage.toFixed(2)} V</div>
                <div className="w-full bg-naval-900 rounded-full h-1.5 overflow-hidden">
                  <div
                    className="bg-cyan-400 h-full"
                    style={{ width: `${((c.voltage - 3.0) / 1.2) * 100}%` }}
                  />
                </div>
              </div>
            ))}
          </div>

          <div className="p-2.5 rounded bg-naval-950 border border-naval-800 text-[11px] text-slate-400 font-sans leading-relaxed">
            <strong className="font-mono text-amber-400">Instrumentation Notice:</strong> Battery temperature is not instrumented in the handbook or BOM; it is shown as not measured. Failsafe auto-ascent triggers at 20% SOC threshold (§4.7).
          </div>
        </div>

        {/* Subsystem Power Breakdown Table (Right 50%) */}
        <div className="lg:col-span-6 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">SUBSYSTEM POWER LOAD BREAKDOWN</span>
            <span className="text-slate-400 text-[10px]">Bus: 14.8V Nominal</span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-[11px]">
              <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
                <tr>
                  <th className="py-2 px-2">SUBSYSTEM</th>
                  <th className="py-2 px-2">BUS RAIL</th>
                  <th className="py-2 px-2">CURRENT</th>
                  <th className="py-2 px-2 text-right">POWER</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                {subsystemLoads.map((s) => (
                  <tr key={s.name} className="hover:bg-naval-850/60 transition-colors">
                    <td className="py-2 px-2 text-white font-sans text-xs">{s.name}</td>
                    <td className="py-2 px-2 text-slate-400">{s.bus}</td>
                    <td className="py-2 px-2 text-cyan-tactical">{s.currentA.toFixed(2)} A</td>
                    <td className="py-2 px-2 text-right text-purple-300 font-bold">{s.powerW.toFixed(1)} W</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="pt-2 border-t border-naval-750 flex justify-between text-xs font-bold text-white">
            <span>AGGREGATE SYSTEM DRAIN:</span>
            <span className="text-cyan-tactical">{subsystemLoads.reduce((a, b) => a + b.powerW, 0).toFixed(1)} W</span>
          </div>
        </div>
      </div>
    </div>
  );
};

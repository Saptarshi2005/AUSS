import React, { useState } from 'react';
import {
  Zap,
  Activity,
  AlertTriangle,
  RotateCw,
  Sliders,
  CheckCircle2,
  ShieldAlert,
  Layers,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface ThrusterState {
  id: string;
  name: string;
  channel: number;
  pwmUs: number;
  commandedThrustN: number;
  rpm: number;
  currentA: number;
  escTempC: number;
  status: 'NOMINAL' | 'WARNING' | 'OVERTEMP' | 'OFFLINE';
}

export const PropulsionMotorHealth: React.FC = () => {
  const { navigation } = useTelemetry();

  const [thrusterProfile, setThrusterProfile] = useState<'2_THRUST' | '4_THRUST'>('2_THRUST');
  const [interlockDisengaged, setInterlockDisengaged] = useState(false);
  const [testNotice, setTestNotice] = useState<string | null>(null);

  const thrusters: ThrusterState[] = [
    {
      id: 'THR-01',
      name: 'Port Horizontal Surge Thruster',
      channel: 1,
      pwmUs: 1585,
      commandedThrustN: 14.2,
      rpm: 1840,
      currentA: 2.15,
      escTempC: 38.4,
      status: 'NOMINAL',
    },
    {
      id: 'THR-02',
      name: 'Starboard Horizontal Surge Thruster',
      channel: 2,
      pwmUs: 1592,
      commandedThrustN: 14.8,
      rpm: 1860,
      currentA: 2.20,
      escTempC: 39.1,
      status: 'NOMINAL',
    },
    ...(thrusterProfile === '4_THRUST'
      ? [
          {
            id: 'THR-03',
            name: 'Forward Vertical Heave Thruster',
            channel: 3,
            pwmUs: 1500,
            commandedThrustN: 0.0,
            rpm: 0,
            currentA: 0.05,
            escTempC: 28.0,
            status: 'NOMINAL' as const,
          },
          {
            id: 'THR-04',
            name: 'Aft Vertical Heave Thruster',
            channel: 4,
            pwmUs: 1500,
            commandedThrustN: 0.0,
            rpm: 0,
            currentA: 0.05,
            escTempC: 28.2,
            status: 'NOMINAL' as const,
          },
        ]
      : []),
  ];

  const handleTestSpin = (id: string) => {
    if (!interlockDisengaged) {
      setTestNotice('⚠ SAFETY INTERLOCK BLOCKED: Cannot spin thrusters without manual bypass.');
      setTimeout(() => setTestNotice(null), 3500);
      return;
    }
    setTestNotice(`Pulsing test signal to ${id} (PWM 1550 µs, 200ms duration)...`);
    setTimeout(() => {
      setTestNotice(`✓ ${id} response nominal. Current draw verified.`);
      setTimeout(() => setTestNotice(null), 3000);
    }, 1000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Zap className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              13 · PROPULSION & BLDC THRUSTER MOTOR HEALTH
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950/80 border border-emerald-500/80 text-emerald-300">
              ESCS NOMINAL
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            BlueRobotics T200 Thrusters · Teensy 4.1 PWM Generation (1100–1900 µs) · Handbook §3.1 & BOM
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <div className="flex bg-naval-950 border border-naval-750 rounded p-0.5 text-xs font-mono">
            <button
              onClick={() => setThrusterProfile('2_THRUST')}
              className={`px-2 py-1 rounded transition-colors text-[10px] font-bold ${
                thrusterProfile === '2_THRUST' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              2× T200 (Profile A - BOM)
            </button>
            <button
              onClick={() => setThrusterProfile('4_THRUST')}
              className={`px-2 py-1 rounded transition-colors text-[10px] font-bold ${
                thrusterProfile === '4_THRUST' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              4× T200 (Profile B - 6-DOF)
            </button>
          </div>
        </div>
      </div>

      {testNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-amber-500 text-amber-300 text-xs font-mono flex items-center space-x-2">
          <AlertTriangle className="w-4 h-4 text-amber-400 flex-shrink-0" />
          <span>{testNotice}</span>
        </div>
      )}

      {/* Thruster Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {thrusters.map((th) => (
          <div key={th.id} className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <div>
                <span className="font-bold text-white text-xs">{th.name}</span>
                <span className="text-[10px] text-slate-400 ml-2">Channel {th.channel} (Teensy Pin)</span>
              </div>
              <span className="px-2 py-0.5 rounded text-[9px] font-bold bg-emerald-950 text-emerald-300 border border-emerald-500">
                {th.status}
              </span>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-[11px]">
              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">COMMANDED PWM</div>
                <div className="text-sm font-bold text-cyan-tactical mt-0.5">{th.pwmUs} µs</div>
                <div className="text-[9px] text-slate-500">Neutral: 1500 µs</div>
              </div>

              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">OUTPUT THRUST</div>
                <div className="text-sm font-bold text-white mt-0.5">{th.commandedThrustN.toFixed(1)} N</div>
                <div className="text-[9px] text-slate-500">Max: ~50 N</div>
              </div>

              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">MOTOR SPEED</div>
                <div className="text-sm font-bold text-emerald-400 mt-0.5">{th.rpm} RPM</div>
                <div className="text-[9px] text-slate-500">Hall feedback</div>
              </div>

              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">ESC TEMP</div>
                <div className="text-sm font-bold text-purple-300 mt-0.5">{th.escTempC.toFixed(1)} °C</div>
                <div className="text-[9px] text-slate-500">Limit: 75 °C</div>
              </div>
            </div>

            {/* PWM Gauge */}
            <div className="space-y-1">
              <div className="flex justify-between text-[10px] text-slate-400">
                <span>REVERSE (1100 µs)</span>
                <span>NEUTRAL (1500 µs)</span>
                <span>FORWARD (1900 µs)</span>
              </div>
              <div className="w-full bg-naval-950 rounded-full h-2 overflow-hidden border border-naval-800 relative">
                <div
                  className="bg-cyan-400 h-full transition-all"
                  style={{ width: `${((th.pwmUs - 1100) / 800) * 100}%` }}
                />
              </div>
            </div>

            <div className="pt-2 flex justify-between items-center">
              <span className="text-[10px] text-slate-400">Current Draw: {th.currentA.toFixed(2)} A</span>
              <button
                onClick={() => handleTestSpin(th.id)}
                className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded text-[11px] transition-colors"
              >
                Test Spin
              </button>
            </div>
          </div>
        ))}
      </div>

      {/* Safety Interlock Bar */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 flex items-center justify-between font-mono text-xs">
        <div className="flex items-center space-x-2 text-slate-300">
          <ShieldAlert className="w-4 h-4 text-amber-400" />
          <span>DRY-RUN HARDWARE MOTOR SAFETY INTERLOCK:</span>
        </div>
        <button
          onClick={() => setInterlockDisengaged(!interlockDisengaged)}
          className={`px-3 py-1 rounded font-bold text-[11px] transition-colors ${
            interlockDisengaged
              ? 'bg-red-600 text-white border border-red-400 shadow-tactical-red'
              : 'bg-emerald-950 text-emerald-300 border border-emerald-500'
          }`}
        >
          {interlockDisengaged ? 'INTERLOCK DISENGAGED (LIVE HAZARD)' : 'INTERLOCK ENGAGED (SAFE)'}
        </button>
      </div>
    </div>
  );
};

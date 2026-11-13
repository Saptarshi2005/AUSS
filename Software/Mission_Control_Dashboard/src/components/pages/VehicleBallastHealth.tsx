import React, { useState } from 'react';
import {
  Anchor,
  Activity,
  AlertTriangle,
  CheckCircle2,
  Droplets,
  Gauge,
  Sliders,
  ShieldCheck,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const VehicleBallastHealth: React.FC = () => {
  const { navigation } = useTelemetry();

  const [bladderVolumeMl, setBladderVolumeMl] = useState(420); // 0 to 800 mL
  const [pumpState, setPumpState] = useState<'IDLE' | 'PUMPING_IN' | 'PURGING_OUT'>('IDLE');
  const [valveFill, setValveFill] = useState<'CLOSED' | 'OPEN'>('CLOSED');
  const [valveVent, setValveVent] = useState<'CLOSED' | 'OPEN'>('CLOSED');
  const [commandNotice, setCommandNotice] = useState<string | null>(null);

  // Hull internal health
  const internalPressureKpa = 101.3;
  const hullTemperatureC = 18.4;
  const outerHydrostaticBar = (1.0 + navigation.depth * 0.0981).toFixed(2);

  const handleBuoyancyTrim = (deltaMl: number) => {
    const next = Math.max(0, Math.min(800, bladderVolumeMl + deltaMl));
    setBladderVolumeMl(next);
    setCommandNotice(`Buoyancy trimmed: Bladder volume adjusted to ${next} mL.`);
    setTimeout(() => setCommandNotice(null), 3000);
  };

  const handleEmergencyBlow = () => {
    setPumpState('PURGING_OUT');
    setValveVent('OPEN');
    setBladderVolumeMl(0);
    setCommandNotice('⚠ EMERGENCY BUOYANCY BLOW ACTIVATED: Bladder emptied to 0 mL for positive ascent!');
    setTimeout(() => {
      setPumpState('IDLE');
      setValveVent('CLOSED');
      setTimeout(() => setCommandNotice(null), 4000);
    }, 2000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Anchor className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              14 · VEHICLE & VARIABLE BUOYANCY SYSTEM (VBS) HEALTH
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950/80 border border-emerald-500/80 text-emerald-300">
              TRIM: NEUTRAL BUOYANCY
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Hydraulic variable volume bladder & hull structural integrity monitoring (Handbook §3.2)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleEmergencyBlow}
            className="px-3 py-1.5 bg-red-600 hover:bg-red-500 text-white rounded font-mono text-xs font-bold tracking-wider transition-colors shadow-tactical-red"
          >
            EMERGENCY BUOYANCY BLOW
          </button>
        </div>
      </div>

      {commandNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-cyan-500 text-cyan-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-cyan-400 flex-shrink-0" />
          <span>{commandNotice}</span>
        </div>
      )}

      {/* Main Grid: Ballast Status & Hull Pressure Integrity */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Ballast Bladder & Pump (Left 60%) */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">VARIABLE BUOYANCY BLADDER (VBS)</span>
            <span className="text-[10px] text-cyan-tactical font-bold">CAPACITY: 800 mL</span>
          </div>

          <div className="grid grid-cols-3 gap-3">
            <div className="bg-naval-950 p-3 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">CURRENT BLADDER VOLUME</div>
              <div className="text-2xl font-bold text-cyan-tactical mt-1">{bladderVolumeMl} mL</div>
              <div className="text-[9px] text-slate-500 mt-0.5">Neutral target: ~420 mL</div>
            </div>

            <div className="bg-naval-950 p-3 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">HYDRAULIC PUMP</div>
              <div className="text-sm font-bold text-emerald-400 mt-2">{pumpState}</div>
              <div className="text-[9px] text-slate-500 mt-1">12V Peristaltic</div>
            </div>

            <div className="bg-naval-950 p-3 rounded border border-naval-800">
              <div className="text-slate-400 text-[10px]">SOLENOID VALVES</div>
              <div className="text-[11px] text-white mt-1">Fill: <span className="text-cyan-tactical">{valveFill}</span></div>
              <div className="text-[11px] text-white">Vent: <span className="text-cyan-tactical">{valveVent}</span></div>
            </div>
          </div>

          {/* Volume Fill Bar */}
          <div className="space-y-1">
            <div className="flex justify-between text-[10px] text-slate-400">
              <span>0 mL (Positive Buoyant / Surface)</span>
              <span>420 mL (Neutral)</span>
              <span>800 mL (Heavy / Dive)</span>
            </div>
            <div className="w-full bg-naval-950 rounded-full h-3 overflow-hidden border border-naval-800">
              <div
                className="bg-cyan-500 h-full transition-all duration-300"
                style={{ width: `${(bladderVolumeMl / 800) * 100}%` }}
              />
            </div>
          </div>

          {/* Trim Controls */}
          <div className="flex items-center space-x-2 pt-2 border-t border-naval-750">
            <span className="text-[11px] text-slate-400">Trim Buoyancy:</span>
            <button
              onClick={() => handleBuoyancyTrim(-50)}
              className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded text-xs"
            >
              -50 mL (Lighter)
            </button>
            <button
              onClick={() => handleBuoyancyTrim(50)}
              className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded text-xs"
            >
              +50 mL (Heavier)
            </button>
            <button
              onClick={() => handleBuoyancyTrim(420 - bladderVolumeMl)}
              className="px-2.5 py-1 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded text-xs"
            >
              Reset to Neutral (420 mL)
            </button>
          </div>
        </div>

        {/* Hull Integrity & Pressure Sensors (Right 40%) */}
        <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">HULL INTEGRITY & PRESSURE</span>
            <span className="text-[10px] text-emerald-400 font-bold">PRESSURE HULL SECURE</span>
          </div>

          <div className="space-y-2 text-[11px]">
            <div className="flex justify-between p-2 rounded bg-naval-950 border border-naval-800">
              <span className="text-slate-400">Internal Pressure:</span>
              <span className="text-white font-bold">{internalPressureKpa.toFixed(1)} kPa (1.00 atm)</span>
            </div>

            <div className="flex justify-between p-2 rounded bg-naval-950 border border-naval-800">
              <span className="text-slate-400">External Hydrostatic:</span>
              <span className="text-cyan-tactical font-bold">{outerHydrostaticBar} bar ({navigation.depth.toFixed(1)}m depth)</span>
            </div>

            <div className="flex justify-between p-2 rounded bg-naval-950 border border-naval-800">
              <span className="text-slate-400">Hull Internal Temperature:</span>
              <span className="text-white font-bold">{hullTemperatureC.toFixed(1)} °C</span>
            </div>

            {/* Leak Sensors Table */}
            <div className="pt-2 border-t border-naval-750 space-y-1.5">
              <span className="text-slate-400 text-[10px] block font-bold">BILGE LEAK SENSORS:</span>
              <div className="flex justify-between items-center text-[10px]">
                <span className="text-slate-300">Forward Sensor:</span>
                <span className="text-emerald-400 font-bold flex items-center space-x-1">
                  <CheckCircle2 className="w-3 h-3" />
                  <span>DRY (OK)</span>
                </span>
              </div>
              <div className="flex justify-between items-center text-[10px]">
                <span className="text-slate-300">Electronics Bay Sensor:</span>
                <span className="text-emerald-400 font-bold flex items-center space-x-1">
                  <CheckCircle2 className="w-3 h-3" />
                  <span>DRY (OK)</span>
                </span>
              </div>
              <div className="flex justify-between items-center text-[10px]">
                <span className="text-slate-300">Aft Battery Bay Sensor:</span>
                <span className="text-emerald-400 font-bold flex items-center space-x-1">
                  <CheckCircle2 className="w-3 h-3" />
                  <span>DRY (OK)</span>
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

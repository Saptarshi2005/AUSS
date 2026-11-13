import React, { useState } from 'react';
import {
  Flame,
  AlertTriangle,
  Info,
  Sliders,
  Eye,
  RefreshCw,
  Sun,
  ShieldAlert,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const ThermalImaging: React.FC = () => {
  const { navigation } = useTelemetry();

  const [palette, setPalette] = useState<'IRONBOW' | 'WHITE_HOT' | 'BLACK_HOT' | 'ARCTIC'>('IRONBOW');
  const [emissivity, setEmissivity] = useState(0.95);
  const [thermalGain, setThermalGain] = useState(70);

  const isSubmerged = navigation.depth > 1.0;

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Flame className="w-5 h-5 text-purple-400" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              07 · LONG-WAVE INFRARED (LWIR) THERMAL IMAGING CONSOLE
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950 border border-purple-500/80 text-purple-300">
              PROPOSED HARDWARE · SURFACE ONLY (§3.4)
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            FLIR Lepton 3.5 (160×120 Radiometric) or Boson Core · Evaluated for surface surveillance & periscope mast deployment
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <div className="flex bg-naval-950 border border-naval-750 rounded p-0.5 text-xs font-mono">
            {(['IRONBOW', 'WHITE_HOT', 'BLACK_HOT', 'ARCTIC'] as const).map((p) => (
              <button
                key={p}
                onClick={() => setPalette(p)}
                className={`px-2 py-1 rounded transition-colors text-[10px] font-bold ${
                  palette === p ? 'bg-purple-600 text-white' : 'text-slate-400 hover:text-white'
                }`}
              >
                {p}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Underwater Physics Limitation Warning Banner */}
      <div className="p-3 bg-amber-950/40 border border-amber-500/60 rounded text-xs font-mono text-amber-200 flex items-start space-x-2.5">
        <AlertTriangle className="w-4 h-4 text-amber-400 mt-0.5 flex-shrink-0" />
        <div className="space-y-1">
          <div className="font-bold text-white">
            PHYSICAL OPTICAL ATTENUATION WARNING (WATER OPACITY TO INFRARED):
          </div>
          <p className="font-sans text-[11px] leading-relaxed text-amber-200/90">
            Water possesses an extremely high absorption coefficient in the 8–14 µm (LWIR) infrared spectrum (&gt;1000 cm⁻¹), resulting in a radiation penetration depth of less than 0.05 mm. Consequently, thermal imaging cannot function underwater. In accordance with handbook §3.4 and BOM Conflict C7, this payload is proposed solely for surface broach operations to detect surface vessel engine exhausts or warm surface contacts.
          </p>
        </div>
      </div>

      {/* Main Grid: Thermal Viewport (Left) + Thermal Physics & Calibration (Right) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Thermal Canvas Display */}
        <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md">
          <div className="flex items-center justify-between">
            <span className="text-xs font-mono font-bold tracking-widest text-slate-200">
              LWIR SENSOR VIEWPORT ({palette} PALETTE)
            </span>
            <span className={`text-[10px] font-mono px-2 py-0.5 rounded font-bold ${
              isSubmerged ? 'bg-red-950 text-red-300 border border-red-800' : 'bg-emerald-950 text-emerald-300'
            }`}>
              {isSubmerged ? 'ATTENUATED (SUBMERGED AT ' + navigation.depth.toFixed(1) + 'm)' : 'ACTIVE (SURFACE MODE)'}
            </span>
          </div>

          {/* Thermal Mock Screen */}
          <div className="relative w-full aspect-video bg-black rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            {/* Gradient / False Color simulation */}
            <div className={`w-full h-full flex flex-col items-center justify-center ${
              isSubmerged
                ? 'bg-slate-950 opacity-90'
                : palette === 'IRONBOW'
                ? 'bg-gradient-to-tr from-purple-900 via-amber-600 to-yellow-300'
                : palette === 'WHITE_HOT'
                ? 'bg-gradient-to-b from-black via-slate-700 to-white'
                : 'bg-gradient-to-b from-white via-slate-400 to-black'
            }`}>
              {isSubmerged ? (
                <div className="text-center font-mono space-y-2 p-6 max-w-md bg-black/80 border border-naval-750 rounded">
                  <ShieldAlert className="w-8 h-8 text-amber-400 mx-auto" />
                  <div className="text-sm font-bold text-white">SENSOR BLINDED BY SEAWATER ABSORPTION</div>
                  <div className="text-[11px] text-slate-400 leading-relaxed font-sans">
                    AUSS-01 is currently submerged at {navigation.depth.toFixed(1)} m depth. The LWIR sensor receives zero thermal radiation due to total absorption. Feed will activate automatically upon surfacing.
                  </div>
                </div>
              ) : (
                <div className="text-center font-mono space-y-1 bg-black/60 px-4 py-2 rounded border border-white/20">
                  <div className="text-xs text-white font-bold">SURFACE HORIZON THERMAL SWEEP</div>
                  <div className="text-[10px] text-yellow-300">Target Signature: 24.2°C (Ambient Sea: 16.4°C)</div>
                </div>
              )}
            </div>

            {/* Thermal Temperature Bar on Right */}
            <div className="absolute right-3 top-6 bottom-6 w-5 bg-gradient-to-t from-blue-700 via-amber-500 to-white rounded border border-white/30 flex flex-col justify-between items-center text-[8px] font-mono font-bold text-white py-1">
              <span>45°</span>
              <span>25°</span>
              <span>10°</span>
            </div>
          </div>
        </div>

        {/* Right Info & Emissivity Tuning */}
        <div className="lg:col-span-4 space-y-4">
          <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-1.5">
              RADIOMETRIC CALIBRATION
            </h3>

            <div className="space-y-3 text-[11px]">
              <div>
                <div className="flex justify-between text-slate-400">
                  <span>Target Emissivity (ε):</span>
                  <span className="text-cyan-tactical font-bold">{emissivity.toFixed(2)} (Water)</span>
                </div>
                <input
                  type="range"
                  min="0.70"
                  max="1.00"
                  step="0.01"
                  value={emissivity}
                  onChange={(e) => setEmissivity(Number(e.target.value))}
                  className="w-full accent-cyan-400 mt-1"
                />
              </div>

              <div>
                <div className="flex justify-between text-slate-400">
                  <span>Thermal Gain / Sensitivity:</span>
                  <span className="text-purple-300 font-bold">{thermalGain}%</span>
                </div>
                <input
                  type="range"
                  min="10"
                  max="100"
                  value={thermalGain}
                  onChange={(e) => setThermalGain(Number(e.target.value))}
                  className="w-full accent-purple-400 mt-1"
                />
              </div>

              <div className="pt-2 border-t border-naval-750 space-y-1 text-slate-400 text-[10px]">
                <div className="flex justify-between">
                  <span>Sensor Core:</span>
                  <span className="text-slate-200">FLIR Boson 640 (Proposed)</span>
                </div>
                <div className="flex justify-between">
                  <span>Spectral Range:</span>
                  <span className="text-slate-200">7.5 – 13.5 µm (LWIR)</span>
                </div>
                <div className="flex justify-between">
                  <span>Thermal Sensitivity:</span>
                  <span className="text-slate-200">&lt; 40 mK (0.04°C)</span>
                </div>
                <div className="flex justify-between">
                  <span>Housing Rating:</span>
                  <span className="text-amber-400">Germanium Lens / IP68 (Unverified)</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

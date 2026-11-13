import React, { useState } from 'react';
import {
  Workflow,
  Cpu,
  Layers,
  Zap,
  Radio,
  Sliders,
  ZoomIn,
  ZoomOut,
  RotateCcw,
  AlertTriangle,
  CheckCircle2,
} from 'lucide-react';
import { MASTER_BOM_DATA } from '../../data/bomData';
import { ref1Img, ref2Img, ref3Img } from '../../assets/images';

export const CircuitDiagrams: React.FC = () => {
  const [activeTab, setActiveTab] = useState<'schematic' | 'wiring' | 'conflicts' | 'gallery'>('schematic');
  const [selectedGalleryKey, setSelectedGalleryKey] = useState<'ref1' | 'ref2' | 'ref3'>('ref2');
  const [zoomLevel, setZoomLevel] = useState<number>(1);

  const galleryImages = {
    ref1: { img: ref1Img, title: 'Reference 1: Overall System Architecture & Management UI' },
    ref2: { img: ref2Img, title: 'Reference 2: Detailed Electronics Schematic & Wiring (24V Industrial)' },
    ref3: { img: ref3Img, title: 'Reference 3: Electronics System Design & Power Distribution (48V Legacy)' },
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Workflow className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              24 · CIRCUIT DIAGRAMS, WIRING SCHEMATICS & POWER ARCHITECTURE
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Reference CAD Schematics (Ref 1, Ref 2, Ref 3) · IPC-2221 High-Current Isolation · Star Grounding Architecture
          </p>
        </div>

        <div className="flex items-center space-x-1 bg-naval-950 border border-naval-750 rounded p-0.5 text-xs font-mono">
          <button
            onClick={() => setActiveTab('schematic')}
            className={`px-3 py-1 rounded transition-colors text-[11px] font-bold ${
              activeTab === 'schematic' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
            }`}
          >
            ELECTRICAL BUS
          </button>
          <button
            onClick={() => setActiveTab('gallery')}
            className={`px-3 py-1 rounded transition-colors text-[11px] font-bold ${
              activeTab === 'gallery' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
            }`}
          >
            REFERENCE CAD PRINTS
          </button>
          <button
            onClick={() => setActiveTab('conflicts')}
            className={`px-3 py-1 rounded transition-colors text-[11px] font-bold ${
              activeTab === 'conflicts' ? 'bg-amber-600 text-white' : 'text-slate-400 hover:text-white'
            }`}
          >
            24V VS 48V VOLTAGE CONFLICT (C1)
          </button>
        </div>
      </div>

      {activeTab === 'schematic' && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 font-mono text-xs">
          {/* 16V Thruster Rail */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">RAW BATTERY RAIL (14.8V NOMINAL)</span>
              <span className="text-[10px] text-cyan-tactical font-bold">HIGH CURRENT</span>
            </div>
            <p className="font-sans text-[11px] text-slate-300 leading-relaxed">
              Feeds directly from 4S10P Samsung INR18650-35E Li-Ion array (12.0V – 16.8V). Supplies 2× BlueRobotics T200 Thrusters via Basic ESCs. Fused at 30A with Pololu high-side MOSFET power switch.
            </p>
            <div className="p-2.5 rounded bg-naval-950 border border-naval-800 text-[10px] text-slate-400 space-y-1">
              <div>Trace Width: 3.2 mm (2 oz Copper IPC-2221)</div>
              <div>Peak Surge Current: 28.0 A</div>
              <div>Filtering: 470 µF Low-ESR Electrolytic</div>
            </div>
          </div>

          {/* 12V Regulated Rail */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">12.0V REGULATED RAIL (COMPUTE / PAYLOAD)</span>
              <span className="text-[10px] text-purple-300 font-bold">BUCK-BOOST</span>
            </div>
            <p className="font-sans text-[11px] text-slate-300 leading-relaxed">
              Step-up/step-down synchronous converter (9–20V input to 12.0V regulated ±1%). Supplies NVIDIA Jetson Orin Nano compute master, BluePrint Oculus Sonar, and Sony IMX477 camera illumination strobe.
            </p>
            <div className="p-2.5 rounded bg-naval-950 border border-naval-800 text-[10px] text-slate-400 space-y-1">
              <div>Continuous Capacity: 5.0 A (60 W)</div>
              <div>Ripple / Noise: &lt; 25 mV p-p</div>
              <div>Thermal Dissipation: Hull contact heatsink</div>
            </div>
          </div>

          {/* 5V / 3.3V Logic Rail */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">5.0V & 3.3V LOGIC AVIONICS RAIL</span>
              <span className="text-[10px] text-emerald-300 font-bold">ISOLATED DIGITAL</span>
            </div>
            <p className="font-sans text-[11px] text-slate-300 leading-relaxed">
              High-efficiency synchronous buck converter powering Teensy 4.1 ARM Cortex-M7, VectorNav VN-100 AHRS, Keller 7LD pressure sensor, Ethernet switch board, and optical leak detection circuitry.
            </p>
            <div className="p-2.5 rounded bg-naval-950 border border-naval-800 text-[10px] text-slate-400 space-y-1">
              <div>Capacity: 3.0 A @ 5.0V / 1.5 A @ 3.3V LDO</div>
              <div>Star Grounding: Isolated from motor ESC ground</div>
              <div>Overvoltage Protection: Zener Crowbar Clamp</div>
            </div>
          </div>
        </div>
      )}

      {activeTab === 'gallery' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
          <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 border-b border-naval-750 pb-2">
            <div>
              <span className="font-bold text-white text-xs">
                {galleryImages[selectedGalleryKey].title}
              </span>
            </div>

            <div className="flex items-center space-x-2">
              <div className="flex bg-naval-950 border border-naval-750 rounded p-0.5">
                {(['ref1', 'ref2', 'ref3'] as const).map((k) => (
                  <button
                    key={k}
                    onClick={() => setSelectedGalleryKey(k)}
                    className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                      selectedGalleryKey === k ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
                    }`}
                  >
                    {k.toUpperCase()}
                  </button>
                ))}
              </div>

              <button
                onClick={() => setZoomLevel((z) => Math.min(2.5, z + 0.25))}
                className="p-1 bg-naval-800 hover:bg-naval-750 text-slate-200 rounded"
                title="Zoom In"
              >
                <ZoomIn className="w-3.5 h-3.5" />
              </button>
              <button
                onClick={() => setZoomLevel((z) => Math.max(0.75, z - 0.25))}
                className="p-1 bg-naval-800 hover:bg-naval-750 text-slate-200 rounded"
                title="Zoom Out"
              >
                <ZoomOut className="w-3.5 h-3.5" />
              </button>
              <button
                onClick={() => setZoomLevel(1)}
                className="p-1 bg-naval-800 hover:bg-naval-750 text-slate-200 rounded"
                title="Reset Zoom"
              >
                <RotateCcw className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>

          <div className="w-full h-[520px] bg-black rounded border border-naval-800 overflow-auto flex items-center justify-center p-4">
            <img
              src={galleryImages[selectedGalleryKey].img}
              alt="Circuit Reference Diagram"
              className="max-w-none transition-transform duration-200 rounded"
              style={{ transform: `scale(${zoomLevel})` }}
            />
          </div>
        </div>
      )}

      {activeTab === 'conflicts' && (
        <div className="bg-naval-900 border border-amber-500/60 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex items-center space-x-2 text-amber-300 font-bold border-b border-naval-750 pb-2">
            <AlertTriangle className="w-4 h-4 text-amber-400" />
            <span>CRITICAL CONFLICT C1: 24V INDUSTRIAL VS 48V SUBSEA VS 4S 14.8V BUS</span>
          </div>

          <p className="font-sans text-xs text-slate-300 leading-relaxed">
            The project documents contain three mutually incompatible electrical bus designs:
          </p>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div className="p-3 bg-naval-950 rounded border border-naval-800 space-y-1">
              <div className="font-bold text-cyan-tactical">HANDBOOK SPECIFICATION (Table 3.1 & BOM)</div>
              <div className="text-white font-bold">4S10P Li-Ion (14.8V Nominal, 16.8V Max)</div>
              <p className="text-[10px] text-slate-400 font-sans">
                Matches the BlueRobotics T200 thruster rating (maximum 16V for continuous duty) and 504 Wh capacity.
              </p>
            </div>

            <div className="p-3 bg-naval-950 rounded border border-naval-800 space-y-1">
              <div className="font-bold text-amber-400">REFERENCE IMAGE 2 (Wiring Diagram)</div>
              <div className="text-white font-bold">24V Industrial Architecture</div>
              <p className="text-[10px] text-slate-400 font-sans">
                Common in commercial ROVs. Direct application to T200 thrusters without buck regulation causes thermal overcurrent failure in ESCs.
              </p>
            </div>

            <div className="p-3 bg-naval-950 rounded border border-naval-800 space-y-1">
              <div className="font-bold text-red-400">REFERENCE IMAGE 3 (Schematic Diagram)</div>
              <div className="text-white font-bold">48V Subsea Bus Architecture</div>
              <p className="text-[10px] text-slate-400 font-sans">
                Requires isolated DC-DC converters for every component. Extreme overvoltage risk if applied directly to 12V avionics.
              </p>
            </div>
          </div>

          <div className="p-3 bg-emerald-950/40 border border-emerald-500/50 rounded text-emerald-300 font-sans text-xs">
            <strong>Prototype Resolution:</strong> The dashboard models the handbook baseline 4S10P Li-Ion array (14.8V nominal, 16.8V max) to ensure strict component safety. Alternative voltages are preserved in the configuration registry.
          </div>
        </div>
      )}
    </div>
  );
};

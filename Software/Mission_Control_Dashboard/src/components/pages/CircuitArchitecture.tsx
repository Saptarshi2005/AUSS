import React, { useState } from 'react';
import {
  Workflow,
  Cpu,
  Layers,
  Zap,
  Radio,
  Sliders,
  ExternalLink,
  ZoomIn,
  ZoomOut,
  RotateCcw,
  Info,
  Maximize2,
  CheckCircle2,
} from 'lucide-react';
import { MASTER_BOM_DATA } from '../../data/bomData';
import { HardwareComponentItem } from '../../types/hardware';
import { ref1Img, ref2Img, ref3Img } from '../../assets/images';

export const CircuitArchitecture: React.FC = () => {
  const [activeTab, setActiveTab] = useState<'schematic' | 'wiring' | 'system_arch' | 'inventory' | 'gallery'>('schematic');
  const [selectedComponent, setSelectedComponent] = useState<HardwareComponentItem | null>(MASTER_BOM_DATA[0] || null);

  // Gallery view controls
  const [selectedGalleryKey, setSelectedGalleryKey] = useState<'ref1' | 'ref2' | 'ref3'>('ref1');
  const [zoomLevel, setZoomLevel] = useState<number>(1);

  const galleryImages = {
    ref1: ref1Img,
    ref2: ref2Img,
    ref3: ref3Img,
  };

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Workflow className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              CIRCUIT DIAGRAMS, WIRING & SYSTEM ARCHITECTURE
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Interactive Multi-Tab CAD Schematics • High-Current Routing IPC-2221 Standards • Star Grounding Domain Isolation
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <span className="text-[10px] font-mono text-cyan-tactical bg-naval-950 px-2.5 py-1 rounded border border-naval-750">
            REFERENCE IMAGES 1, 2, 3 VERIFIED
          </span>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex flex-wrap gap-1 bg-naval-950 p-1 rounded border border-naval-750 font-mono text-xs">
        <button
          onClick={() => setActiveTab('schematic')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'schematic' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Zap className="w-3.5 h-3.5" />
          <span>A. ELECTRICAL SCHEMATIC</span>
        </button>

        <button
          onClick={() => setActiveTab('wiring')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'wiring' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Layers className="w-3.5 h-3.5" />
          <span>B. PHYSICAL WIRING HARNESS</span>
        </button>

        <button
          onClick={() => setActiveTab('system_arch')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'system_arch' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Workflow className="w-3.5 h-3.5" />
          <span>C. SYSTEM DATA ARCHITECTURE</span>
        </button>

        <button
          onClick={() => setActiveTab('inventory')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'inventory' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Cpu className="w-3.5 h-3.5" />
          <span>D. COMPONENT INVENTORY</span>
        </button>

        <button
          onClick={() => setActiveTab('gallery')}
          className={`px-3 py-1.5 rounded font-semibold transition-colors flex items-center space-x-1.5 ${
            activeTab === 'gallery' ? 'bg-cyan-600 text-white shadow-tactical-cyan' : 'text-slate-400 hover:text-white'
          }`}
        >
          <Maximize2 className="w-3.5 h-3.5" />
          <span>E. HI-RES REFERENCE GALLERY</span>
        </button>
      </div>

      {/* TAB A: ELECTRICAL SCHEMATIC (Interactive SVG Architecture) */}
      {activeTab === 'schematic' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-4 shadow-md space-y-3">
            <div className="flex items-center justify-between pb-2 border-b border-naval-750">
              <span className="font-mono text-xs font-bold text-white">
                POWER CONDITIONING & INTERCONNECTED SUBSYSTEM SCHEMATIC
              </span>
              <span className="text-[10px] font-mono text-cyan-tactical">
                Click any component to inspect pinout & interface
              </span>
            </div>

            {/* Interactive SVG Diagram */}
            <div className="w-full h-[450px] bg-naval-950 rounded-lg border border-naval-800 p-2 overflow-auto flex items-center justify-center">
              <svg viewBox="0 0 900 500" className="w-full h-full min-w-[750px]">
                {/* Background grid */}
                <defs>
                  <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                    <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#131e36" strokeWidth="0.8" />
                  </pattern>
                </defs>
                <rect width="900" height="500" fill="url(#grid)" />

                {/* Section Boxes */}
                {/* 1. Power Supply Box */}
                <rect x="20" y="20" width="230" height="210" rx="6" fill="#090e1c" stroke="#3b82f6" strokeWidth="1.5" strokeDasharray="4 2" />
                <text x="30" y="40" fill="#60a5fa" fontSize="11" fontFamily="monospace" fontWeight="bold">POWER INPUT & PROTECTION</text>

                {/* Battery Pack */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-15') || null)} className="cursor-pointer">
                  <rect x="35" y="60" width="90" height="60" rx="4" fill="#172543" stroke="#3b82f6" strokeWidth="1.2" />
                  <text x="45" y="85" fill="#ffffff" fontSize="10" fontFamily="monospace" fontWeight="bold">4S10P Li-ion</text>
                  <text x="45" y="100" fill="#93c5fd" fontSize="9" fontFamily="monospace">14.4V 35Ah</text>
                </g>

                {/* Fuse & TVS */}
                <path d="M 125 90 L 155 90" stroke="#ef4444" strokeWidth="2.5" />
                <rect x="155" y="75" width="75" height="30" rx="4" fill="#1e293b" stroke="#f59e0b" strokeWidth="1.2" />
                <text x="163" y="93" fill="#fef08a" fontSize="9" fontFamily="monospace">70A Fuse+TVS</text>

                {/* DC-DC Buck stages */}
                <path d="M 190 105 L 190 140 L 45 140" stroke="#f59e0b" strokeWidth="2" fill="none" />
                <rect x="35" y="150" width="95" height="55" rx="4" fill="#172543" stroke="#10b981" strokeWidth="1.2" />
                <text x="42" y="172" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">DC-DC Buck 12V</text>
                <text x="42" y="188" fill="#a7f3d0" fontSize="8" fontFamily="monospace">5A (Jetson/Sensors)</text>

                <rect x="145" y="150" width="95" height="55" rx="4" fill="#172543" stroke="#10b981" strokeWidth="1.2" />
                <text x="152" y="172" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">DC-DC Buck 5V</text>
                <text x="152" y="188" fill="#a7f3d0" fontSize="8" fontFamily="monospace">5A (Teensy/Logic)</text>

                {/* 2. Processing & Flight Control Box */}
                <rect x="280" y="20" width="340" height="280" rx="6" fill="#090e1c" stroke="#00f0ff" strokeWidth="1.5" />
                <text x="295" y="40" fill="#00f0ff" fontSize="11" fontFamily="monospace" fontWeight="bold">DUAL-PROCESSOR CONTROL ARCHITECTURE</text>

                {/* Master: Jetson Orin Nano */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-01') || null)} className="cursor-pointer">
                  <rect x="300" y="60" width="140" height="100" rx="4" fill="#111c38" stroke="#00f0ff" strokeWidth="1.5" />
                  <text x="312" y="85" fill="#ffffff" fontSize="11" fontFamily="monospace" fontWeight="bold">Jetson Orin Nano</text>
                  <text x="312" y="102" fill="#67e8f9" fontSize="9" fontFamily="monospace">Master Processor</text>
                  <text x="312" y="117" fill="#94a3b8" fontSize="8" fontFamily="monospace">• ROS 2 Humble</text>
                  <text x="312" y="130" fill="#94a3b8" fontSize="8" fontFamily="monospace">• OctoMap / SLAM</text>
                  <text x="312" y="143" fill="#94a3b8" fontSize="8" fontFamily="monospace">• TensorRT YOLOv8</text>
                </g>

                {/* Slave: Teensy 4.1 */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-02') || null)} className="cursor-pointer">
                  <rect x="465" y="60" width="140" height="100" rx="4" fill="#111c38" stroke="#10b981" strokeWidth="1.5" />
                  <text x="480" y="85" fill="#ffffff" fontSize="11" fontFamily="monospace" fontWeight="bold">Teensy 4.1 (M7)</text>
                  <text x="480" y="102" fill="#6ee7b7" fontSize="9" fontFamily="monospace">Slave Flight Controller</text>
                  <text x="480" y="117" fill="#94a3b8" fontSize="8" fontFamily="monospace">• 100 Hz PID Loop</text>
                  <text x="480" y="130" fill="#94a3b8" fontSize="8" fontFamily="monospace">• micro-ROS Client</text>
                  <text x="480" y="143" fill="#94a3b8" fontSize="8" fontFamily="monospace">• Table 4.1 Failsafe</text>
                </g>

                {/* Inter-processor Bus */}
                <path d="M 440 100 L 465 100" stroke="#f59e0b" strokeWidth="2.5" />
                <text x="442" y="93" fill="#fef08a" fontSize="7" fontFamily="monospace">UDP/UART</text>

                {/* GbE Switch below processors */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-03') || null)} className="cursor-pointer">
                  <rect x="300" y="190" width="305" height="40" rx="4" fill="#172543" stroke="#64748b" strokeWidth="1.2" />
                  <text x="375" y="215" fill="#ffffff" fontSize="10" fontFamily="monospace" fontWeight="bold">5-Port Gigabit Ethernet Switch (192.168.2.x)</text>
                </g>
                <path d="M 370 160 L 370 190" stroke="#60a5fa" strokeWidth="2" />
                <path d="M 535 160 L 535 190" stroke="#60a5fa" strokeWidth="2" />

                {/* 3. Motor Drive & Propulsion Box */}
                <rect x="650" y="20" width="230" height="210" rx="6" fill="#090e1c" stroke="#f97316" strokeWidth="1.5" strokeDasharray="4 2" />
                <text x="665" y="40" fill="#fb923c" fontSize="11" fontFamily="monospace" fontWeight="bold">PROPULSION & ESCs</text>

                {/* Basic ESC 500s */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-19') || null)} className="cursor-pointer">
                  <rect x="670" y="60" width="90" height="45" rx="4" fill="#1e293b" stroke="#f97316" strokeWidth="1.2" />
                  <text x="680" y="82" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">Basic ESC 1</text>
                  <text x="680" y="95" fill="#fed7aa" fontSize="8" fontFamily="monospace">Port 50A BLHeli</text>
                </g>

                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-19') || null)} className="cursor-pointer">
                  <rect x="775" y="60" width="90" height="45" rx="4" fill="#1e293b" stroke="#f97316" strokeWidth="1.2" />
                  <text x="785" y="82" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">Basic ESC 2</text>
                  <text x="785" y="95" fill="#fed7aa" fontSize="8" fontFamily="monospace">Stbd 50A BLHeli</text>
                </g>

                {/* T200 Thrusters */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-18') || null)} className="cursor-pointer">
                  <rect x="670" y="130" width="90" height="45" rx="4" fill="#172543" stroke="#38bdf8" strokeWidth="1.2" />
                  <text x="685" y="152" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">T200 Thruster</text>
                  <text x="685" y="165" fill="#bae6fd" fontSize="8" fontFamily="monospace">Port Motor</text>
                </g>

                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-18') || null)} className="cursor-pointer">
                  <rect x="775" y="130" width="90" height="45" rx="4" fill="#172543" stroke="#38bdf8" strokeWidth="1.2" />
                  <text x="790" y="152" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">T200 Thruster</text>
                  <text x="790" y="165" fill="#bae6fd" fontSize="8" fontFamily="monospace">Stbd Motor</text>
                </g>

                <path d="M 715 105 L 715 130" stroke="#f97316" strokeWidth="2" />
                <path d="M 820 105 L 820 130" stroke="#f97316" strokeWidth="2" />

                {/* 4. Sensors Box (Bottom Left) */}
                <rect x="20" y="260" width="400" height="210" rx="6" fill="#090e1c" stroke="#c084fc" strokeWidth="1.5" />
                <text x="35" y="280" fill="#c084fc" fontSize="11" fontFamily="monospace" fontWeight="bold">NAVIGATION & SURVEILLANCE SENSORS</text>

                {/* VN-100 */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-05') || null)} className="cursor-pointer">
                  <rect x="35" y="295" width="85" height="50" rx="4" fill="#172543" stroke="#c084fc" strokeWidth="1.2" />
                  <text x="43" y="318" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">VN-100 AHRS</text>
                  <text x="43" y="332" fill="#e9d5ff" fontSize="8" fontFamily="monospace">TTL Serial 100Hz</text>
                </g>

                {/* DVL A50 */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-08') || null)} className="cursor-pointer">
                  <rect x="130" y="295" width="85" height="50" rx="4" fill="#172543" stroke="#34d399" strokeWidth="1.2" />
                  <text x="140" y="318" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">DVL A50</text>
                  <text x="140" y="332" fill="#a7f3d0" fontSize="8" fontFamily="monospace">GbE / TCP/IP</text>
                </g>

                {/* Bar30 Depth */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-06') || null)} className="cursor-pointer">
                  <rect x="225" y="295" width="85" height="50" rx="4" fill="#172543" stroke="#38bdf8" strokeWidth="1.2" />
                  <text x="235" y="318" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">Bar30 MS5837</text>
                  <text x="235" y="332" fill="#bae6fd" fontSize="8" fontFamily="monospace">Diff I2C PCA9615</text>
                </g>

                {/* exploreHD Camera */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-09') || null)} className="cursor-pointer">
                  <rect x="320" y="295" width="85" height="50" rx="4" fill="#172543" stroke="#f43f5e" strokeWidth="1.2" />
                  <text x="328" y="318" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">exploreHD Cam</text>
                  <text x="328" y="332" fill="#fecdd3" fontSize="8" fontFamily="monospace">USB 2.0 1080p</text>
                </g>

                {/* Ping360 Sonar */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-11') || null)} className="cursor-pointer">
                  <rect x="35" y="360" width="115" height="50" rx="4" fill="#172543" stroke="#00f0ff" strokeWidth="1.2" />
                  <text x="45" y="383" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">Ping360 Sonar</text>
                  <text x="45" y="397" fill="#67e8f9" fontSize="8" fontFamily="monospace">750 kHz FLS Ethernet</text>
                </g>

                {/* Dual Lumens */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-10') || null)} className="cursor-pointer">
                  <rect x="160" y="360" width="115" height="50" rx="4" fill="#172543" stroke="#f59e0b" strokeWidth="1.2" />
                  <text x="170" y="383" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">Dual Lumens</text>
                  <text x="170" y="397" fill="#fef08a" fontSize="8" fontFamily="monospace">3000 lm Subsea Light</text>
                </g>

                {/* 5. Comms Box (Bottom Right) */}
                <rect x="450" y="320" width="430" height="150" rx="6" fill="#090e1c" stroke="#3b82f6" strokeWidth="1.5" />
                <text x="465" y="340" fill="#93c5fd" fontSize="11" fontFamily="monospace" fontWeight="bold">BI-MODAL COMMUNICATIONS & DOCKING</text>

                {/* Modem-M64 */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-13') || null)} className="cursor-pointer">
                  <rect x="470" y="355" width="125" height="55" rx="4" fill="#172543" stroke="#60a5fa" strokeWidth="1.2" />
                  <text x="480" y="378" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">Modem-M64</text>
                  <text x="480" y="392" fill="#bfdbfe" fontSize="8" fontFamily="monospace">Acoustic 64 bps Subsea</text>
                </g>

                {/* RockBLOCK 9603 */}
                <g onClick={() => setSelectedComponent(MASTER_BOM_DATA.find(c => c.id === 'BOM-14') || null)} className="cursor-pointer">
                  <rect x="610" y="355" width="125" height="55" rx="4" fill="#172543" stroke="#e879f9" strokeWidth="1.2" />
                  <text x="620" y="378" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">RockBLOCK 9603</text>
                  <text x="620" y="392" fill="#f5d0fe" fontSize="8" fontFamily="monospace">Iridium SBD SATCOM</text>
                </g>

                {/* WPT Inductive Receiver */}
                <rect x="750" y="355" width="115" height="55" rx="4" fill="#172543" stroke="#a855f7" strokeWidth="1.2" />
                <text x="760" y="378" fill="#ffffff" fontSize="9" fontFamily="monospace" fontWeight="bold">WPT Resonant Coil</text>
                <text x="760" y="392" fill="#d8b4fe" fontSize="8" fontFamily="monospace">LCC-LCC Docking Pad</text>
              </svg>
            </div>
          </div>

          {/* Right Column: Selected Component Inspection Modal / Drawer */}
          <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5 flex items-center space-x-1.5">
              <Info className="w-4 h-4 text-cyan-tactical" />
              <span>INTERACTIVE COMPONENT INSPECTION</span>
            </h3>

            {selectedComponent ? (
              <div className="space-y-2 text-[11px] text-slate-300">
                <div className="border-b border-naval-750 pb-2">
                  <span className="text-[10px] text-cyan-tactical block font-bold">{selectedComponent.id} • {selectedComponent.subsystem}</span>
                  <div className="font-sans font-bold text-sm text-white">{selectedComponent.componentName}</div>
                  <div className="text-slate-400 text-[10px]">Model: {selectedComponent.model}</div>
                </div>

                <div className="p-2.5 rounded bg-naval-950 border border-naval-750 space-y-1">
                  <div className="text-slate-400 text-[10px]">ELECTRICAL & INTERFACE SPECS:</div>
                  <div>Interface: <strong className="text-white">{selectedComponent.interfaceType}</strong></div>
                  <div>Supply Voltage: <strong className="text-cyan-tactical">{selectedComponent.supplyVoltage}</strong></div>
                  <div>Power Consumption: <strong className="text-amber-300">{selectedComponent.powerDrawWatts}</strong></div>
                  <div>Depth Rating: <strong className="text-white">{selectedComponent.depthRatingM > 0 ? `${selectedComponent.depthRatingM} m` : 'Atmospheric (Internal)'}</strong></div>
                  <div>Integration Tier: <strong className="text-emerald-400">{selectedComponent.integrationStatus}</strong></div>
                </div>

                <div className="p-2.5 rounded bg-naval-950 border border-naval-750 space-y-1">
                  <div className="text-slate-400 text-[10px]">ENGINEERING PURPOSE:</div>
                  <p className="font-sans text-xs text-white leading-relaxed">
                    {selectedComponent.purpose}
                  </p>
                </div>

                <div className="p-2 rounded bg-naval-850 border border-naval-750 text-[10px] space-y-0.5">
                  <div className="text-slate-400">Handbook Citation: <span className="text-cyan-300">{selectedComponent.handbookReference}</span></div>
                  <div className="text-slate-400">Engineering Notes: <span className="text-slate-200">{selectedComponent.notes}</span></div>
                </div>
              </div>
            ) : (
              <div className="text-slate-500 text-center py-12">
                Click any component in the schematic to inspect pinout and wiring parameters.
              </div>
            )}
          </div>
        </div>
      )}

      {/* TAB B: PHYSICAL WIRING HARNESS */}
      {activeTab === 'wiring' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">
              COLOR-CODED WIRING HARNESS SPECIFICATION (REFERENCE IMAGES 2 & 3)
            </span>
            <span className="text-[10px] text-cyan-tactical">IPC-2221 Design Rules</span>
          </div>

          {/* Color Legend */}
          <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-2 text-center text-[10px]">
            <div className="p-2 rounded bg-naval-850 border border-red-500/40 text-red-400 font-bold">Red: 14.4V / 24V Power</div>
            <div className="p-2 rounded bg-naval-850 border border-amber-500/40 text-amber-400 font-bold">Orange: 12.0V Rail</div>
            <div className="p-2 rounded bg-naval-850 border border-emerald-500/40 text-emerald-400 font-bold">Green: 5.0V Logic</div>
            <div className="p-2 rounded bg-naval-850 border border-cyan-500/40 text-cyan-300 font-bold">Blue: 3.3V Logic</div>
            <div className="p-2 rounded bg-naval-850 border border-slate-700 text-slate-300 font-bold">Black: Solid Ground</div>
            <div className="p-2 rounded bg-naval-850 border border-purple-500/40 text-purple-300 font-bold">Purple: I2C/SPI Data</div>
            <div className="p-2 rounded bg-naval-850 border border-orange-500/40 text-orange-300 font-bold">Brown: PWM Motor</div>
            <div className="p-2 rounded bg-naval-850 border border-violet-500/40 text-violet-300 font-bold">Gray: WPT Resonant</div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div className="p-3 rounded bg-naval-950 border border-naval-750 space-y-2">
              <h4 className="text-white font-bold text-xs border-b border-naval-800 pb-1">High-Current Routing & Star Ground (§3.4):</h4>
              <p className="text-[11px] text-slate-300 leading-relaxed font-sans">
                To prevent 54A thruster ground bounce from corrupting sensitive IMU ($VNYMR) and Bar30 depth measurements, all subsystem return paths meet at a single central star ground copper post mounted directly to the battery negative terminal. No digital signal currents return through motor ground planes.
              </p>
            </div>

            <div className="p-3 rounded bg-naval-950 border border-naval-750 space-y-2">
              <h4 className="text-white font-bold text-xs border-b border-naval-800 pb-1">4-Layer PCB Stack-up Rules (§3.2):</h4>
              <p className="text-[11px] text-slate-300 leading-relaxed font-sans">
                Layer 1: 2 oz signal & low power differential pairs (USB, GbE, UART). Layer 2: 1 oz unbroken 100% reference ground shield. Layer 3: 1 oz split power planes (+12V, +5V, +3.3V). Layer 4: 2 oz heavy copper polygon pours dedicated to high-current ESC battery feeds.
              </p>
            </div>
          </div>
        </div>
      )}

      {/* TAB C: SYSTEM DATA ARCHITECTURE (ROS 2 Humble / micro-ROS Data Flow) */}
      {activeTab === 'system_arch' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-4 shadow-md font-mono text-xs">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">
              SYSTEM DATA FLOW: SENSORS → MICRO-ROS → ROS 2 HUMBLE → C2 CLOUD BACKEND
            </span>
            <span className="text-[10px] text-emerald-400 font-bold">DDS Topic Architecture</span>
          </div>

          <div className="p-4 bg-naval-950 rounded-lg border border-naval-800 space-y-3 font-mono text-xs">
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-center">
              <div className="p-3 rounded bg-naval-900 border border-cyan-500/40">
                <div className="font-bold text-cyan-tactical">1. SENSORS (100 Hz / I2C / UART)</div>
                <div className="text-[10px] text-slate-400 mt-1">Bar30 • VN-100 • DVL A50 • Ping360 • exploreHD</div>
              </div>

              <div className="p-3 rounded bg-naval-900 border border-emerald-500/40">
                <div className="font-bold text-emerald-400">2. TEENSY 4.1 (micro-ROS Client)</div>
                <div className="text-[10px] text-slate-400 mt-1">100 Hz PID Loop • Table 4.1 Failsafe • PWM Output</div>
              </div>

              <div className="p-3 rounded bg-naval-900 border border-purple-500/40">
                <div className="font-bold text-purple-300">3. JETSON ORIN NANO (ROS 2 Humble)</div>
                <div className="text-[10px] text-slate-400 mt-1">50 Hz EKF • OctoMap SLAM • FP16 TensorRT YOLOv8</div>
              </div>
            </div>

            <div className="p-3 rounded bg-naval-900 border border-naval-700 font-mono text-[11px] space-y-1">
              <span className="text-cyan-tactical font-bold block mb-1">Active DDS Topic Interface Mappings:</span>
              <div className="text-slate-300">• <span className="text-white font-bold">/auss/imu</span> (sensor_msgs/msg/Imu): 100 Hz orientation & angular gyro rates</div>
              <div className="text-slate-300">• <span className="text-white font-bold">/auss/dvl_odom</span> (nav_msgs/msg/Odometry): 50 Hz true seabed linear velocity</div>
              <div className="text-slate-300">• <span className="text-white font-bold">/auss/depth_odom</span> (nav_msgs/msg/Odometry): Absolute pressure depth Z</div>
              <div className="text-slate-300">• <span className="text-white font-bold">/cmd_vel</span> (geometry_msgs/msg/Twist): Surge & Yaw velocity command</div>
              <div className="text-slate-300">• <span className="text-white font-bold">/auss/failsafe_state</span> (std_msgs/msg/UInt8): Current Table 4.1 failsafe state</div>
            </div>
          </div>
        </div>
      )}

      {/* TAB D: COMPONENT INVENTORY TABLE */}
      {activeTab === 'inventory' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 shadow-md font-mono text-xs">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">HARDWARE COMPONENT INVENTORY (MASTER BOM AUDIT)</span>
            <span className="text-slate-400 text-[10px]">Total {MASTER_BOM_DATA.length} Verified Subsystems</span>
          </div>

          <div className="overflow-x-auto max-h-[500px] overflow-y-auto">
            <table className="w-full text-left text-[11px]">
              <thead className="sticky top-0 bg-naval-900 border-b border-naval-750 text-slate-400 text-[10px]">
                <tr>
                  <th className="py-2 px-1.5">ID</th>
                  <th className="py-2 px-1.5">NAME</th>
                  <th className="py-2 px-1.5">SUBSYSTEM</th>
                  <th className="py-2 px-1.5">INTERFACE</th>
                  <th className="py-2 px-1.5">SUPPLY</th>
                  <th className="py-2 px-1.5">POWER</th>
                  <th className="py-2 px-1.5">STATUS</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                {MASTER_BOM_DATA.map((comp) => (
                  <tr
                    key={comp.id}
                    onClick={() => setSelectedComponent(comp)}
                    className="hover:bg-naval-850 cursor-pointer transition-colors"
                  >
                    <td className="py-2 px-1.5 font-bold text-cyan-tactical">{comp.id}</td>
                    <td className="py-2 px-1.5 text-white font-medium">{comp.componentName}</td>
                    <td className="py-2 px-1.5 text-slate-300">{comp.subsystem}</td>
                    <td className="py-2 px-1.5 text-slate-400 truncate max-w-[150px]">{comp.interfaceType}</td>
                    <td className="py-2 px-1.5 text-cyan-300">{comp.supplyVoltage}</td>
                    <td className="py-2 px-1.5 text-amber-300">{comp.powerDrawWatts}</td>
                    <td className="py-2 px-1.5">
                      <span className="px-1.5 py-0.2 rounded text-[9px] font-bold bg-emerald-950 text-emerald-400 border border-emerald-800">
                        {comp.integrationStatus}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB E: HI-RES REFERENCE GALLERY */}
      {activeTab === 'gallery' && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 shadow-md font-mono text-xs">
          <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 border-b border-naval-750 pb-2">
            <div className="flex space-x-2">
              <button
                onClick={() => setSelectedGalleryKey('ref1')}
                className={`px-3 py-1.5 rounded font-bold transition-colors ${
                  selectedGalleryKey === 'ref1' ? 'bg-cyan-600 text-white' : 'bg-naval-800 text-slate-300'
                }`}
              >
                Ref 1: System Layout & UI
              </button>
              <button
                onClick={() => setSelectedGalleryKey('ref2')}
                className={`px-3 py-1.5 rounded font-bold transition-colors ${
                  selectedGalleryKey === 'ref2' ? 'bg-cyan-600 text-white' : 'bg-naval-800 text-slate-300'
                }`}
              >
                Ref 2: 24V Schematic & Wiring
              </button>
              <button
                onClick={() => setSelectedGalleryKey('ref3')}
                className={`px-3 py-1.5 rounded font-bold transition-colors ${
                  selectedGalleryKey === 'ref3' ? 'bg-cyan-600 text-white' : 'bg-naval-800 text-slate-300'
                }`}
              >
                Ref 3: 48V Electronics Design
              </button>
            </div>

            <div className="flex items-center space-x-2">
              <button
                onClick={() => setZoomLevel(Math.max(0.75, zoomLevel - 0.25))}
                className="p-1.5 rounded bg-naval-800 hover:bg-naval-750 text-slate-300"
                title="Zoom Out"
              >
                <ZoomOut className="w-4 h-4" />
              </button>
              <span className="text-white text-xs">{Math.round(zoomLevel * 100)}%</span>
              <button
                onClick={() => setZoomLevel(Math.min(2.5, zoomLevel + 0.25))}
                className="p-1.5 rounded bg-naval-800 hover:bg-naval-750 text-slate-300"
                title="Zoom In"
              >
                <ZoomIn className="w-4 h-4" />
              </button>
              <button
                onClick={() => setZoomLevel(1)}
                className="p-1.5 rounded bg-naval-800 hover:bg-naval-750 text-slate-300"
                title="Reset Zoom"
              >
                <RotateCcw className="w-4 h-4" />
              </button>
            </div>
          </div>

          <div className="w-full h-[520px] bg-naval-950 rounded-lg border border-naval-800 overflow-auto p-4 flex items-center justify-center">
            <img
              src={galleryImages[selectedGalleryKey]}
              alt="Engineering Reference Schematic"
              className="max-w-none transition-transform duration-200 rounded shadow-2xl"
              style={{ transform: `scale(${zoomLevel})`, transformOrigin: 'center center' }}
            />
          </div>
        </div>
      )}
    </div>
  );
};

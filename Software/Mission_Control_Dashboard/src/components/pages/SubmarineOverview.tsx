import React, { useState } from 'react';
import {
  Box,
  Layers,
  Zap,
  Radio,
  Sliders,
  CheckCircle2,
  AlertTriangle,
  Info,
  Maximize2,
  Cpu,
  Compass,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { ref1Img } from '../../assets/images';

interface SubmarineRegion {
  id: string;
  name: string;
  description: string;
  subsystems: string[];
  xPercent: number; // For interactive pin positioning
  yPercent: number;
  health: 'HEALTHY' | 'WARNING' | 'STANDBY';
  telemetryFields: { label: string; value: string }[];
  documentationRef: string;
}

export const SubmarineOverview: React.FC = () => {
  const { navigation, power, sensors, healthGrid } = useTelemetry();

  const [selectedRegionId, setSelectedRegionId] = useState<string>('nose_sonar');

  const regions: SubmarineRegion[] = [
    {
      id: 'nose_sonar',
      name: '1. Nose Cone & Acoustic Sonar Assembly',
      description: 'Streamlined hemispherical acoustic radome housing the forward-looking imaging sonar (Ping360 mechanical scanning / Oculus M750d multibeam). Performs 360° obstacle and threat surveillance.',
      subsystems: ['Ping360 Sonar (750 kHz)', 'Acoustic Radome Housing', 'Forward Sonar Bracket (0.4m fwd / 0.15m down)'],
      xPercent: 12,
      yPercent: 48,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Sonar Status', value: sensors.forwardSonarStatus },
        { label: 'Operating Freq', value: '750 kHz' },
        { label: 'Range Setting', value: '30 m' },
      ],
      documentationRef: 'Handbook §1.3 (Sonar Physics) & §6.1',
    },
    {
      id: 'camera_lights',
      name: '2. Optical Camera & Subsea Illumination Bay',
      description: 'Anodized 6061-T6 aluminum optical pod with quartz flat port for DeepWater exploreHD 3.0 camera, flanked by dual Blue Robotics Lumen subsea LED lights (3000 lumens total).',
      subsystems: ['exploreHD 3.0 (400m)', '2x Lumen Subsea Lights (1500 lm each)', 'Sapphire / Quartz Optical Port'],
      xPercent: 22,
      yPercent: 52,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Camera Stream', value: sensors.opticalCameraStatus },
        { label: 'Video Encoding', value: '1080p30 H.264' },
        { label: 'Light Power', value: '9 W (30% PWM)' },
      ],
      documentationRef: 'BOM Row 17 & 18, Camera_Options Sheet',
    },
    {
      id: 'nav_sensors',
      name: '3. Navigation Sensors (DVL & IMU Cluster)',
      description: 'Downward-facing acoustic well for Water Linked DVL A50 (Doppler Velocity Log) measuring 3-axis true seabed velocity, paired with VectorNav VN-100 industrial 9-axis AHRS.',
      subsystems: ['Water Linked DVL A50', 'VectorNav VN-100 Rugged IMU', 'Bar30 MS5837 Depth Sensor'],
      xPercent: 34,
      yPercent: 62,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'DVL Bottom Lock', value: navigation.dvlBottomTrackLock ? 'LOCKED (4-BEAM)' : 'LOST' },
        { label: 'Seabed Altitude', value: `${navigation.dvlAltitudeM.toFixed(1)} m` },
        { label: 'Surge Vel (u)', value: `${navigation.linearVelocity.u.toFixed(2)} m/s` },
      ],
      documentationRef: 'Handbook §3.1, §4.5.1, §4.5.2, §5.1',
    },
    {
      id: 'electronics_bay',
      name: '4. Central Electronics Bay & Computing Stack',
      description: 'Internal 4-layer FR4 motherboard rack hosting master NVIDIA Jetson Orin Nano Super and slave Teensy 4.1, 5-port GbE switch, DC-DC buck regulators, and star grounding post.',
      subsystems: ['Jetson Orin Nano (8 GB)', 'Teensy 4.1 (600 MHz M7)', '5-Port GbE Switch', 'Custom 4-Layer PCB'],
      xPercent: 48,
      yPercent: 45,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Orin Nano SoC', value: 'ROS 2 Humble Active' },
        { label: 'Teensy Loop Rate', value: '100 Hz PID' },
        { label: 'Storage NVMe', value: `${sensors.storageNvmeFreeGb.toFixed(0)} GB Free` },
      ],
      documentationRef: 'Handbook Chapter 3 & Chapter 4',
    },
    {
      id: 'battery_bay',
      name: '5. Battery & Power Distribution Bay',
      description: 'Low-keel ballast battery housing holding 40x Samsung INR18650-35E cells in 4S10P configuration (14.4V nom, 504 Wh), Daly 60A Smart BMS, and INA228 power monitors.',
      subsystems: ['4S10P Li-ion Pack (504 Wh)', 'Daly 60A Smart BMS', '3x INA228 Monitors', '70A Main Fuse + TVS'],
      xPercent: 62,
      yPercent: 55,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Pack SOC', value: `${power.socPct.toFixed(1)}%` },
        { label: 'Bus Voltage', value: `${power.packVoltageV.toFixed(2)} V` },
        { label: 'Power Consumption', value: `${power.powerDrawWatts.toFixed(0)} W` },
      ],
      documentationRef: 'Handbook §3.5 & §4.7',
    },
    {
      id: 'ballast_system',
      name: '6. Variable Ballast System (VBE Smart Buoyancy)',
      description: 'Hydraulic bladder buoyancy engine: miniature reversible oil pump transfers oil between internal reservoir and external bladder to adjust net displacement by ±1.0 L for silent depth hovering.',
      subsystems: ['Hydraulic Oil Reservoir (1.0 L)', 'Reversible Gear Pump', '2-Way Latching Solenoid Valve'],
      xPercent: 74,
      yPercent: 46,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Bladder Trim', value: '0.0 L (Neutral)' },
        { label: 'Valve State', value: 'SEALED' },
        { label: 'Failsafe Action', value: 'Positive Blow on Low Batt' },
      ],
      documentationRef: 'Handbook §2.4 & §4.7',
    },
    {
      id: 'satcom_mast',
      name: '7. Topology B Fixed Surfacing Mast & Radome',
      description: 'Dorsal fixed mast holding E-glass/epoxy RF-transparent radome >= 300 mm clear of the ocean surface when breached. Housed inside: RockBLOCK 9603 SATCOM, GNSS L1 patch, and waterline probe.',
      subsystems: ['RockBLOCK 9603 SBD', 'u-blox GNSS L1 Patch Antenna', 'Waterline Conductivity Probe (2s Dry)'],
      xPercent: 82,
      yPercent: 24,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Mast Clearance', value: '+300 mm Nominal' },
        { label: 'Conductivity Probe', value: navigation.depthM > 1 ? 'SUBMERGED (WET)' : 'DRY (ACTIVE)' },
        { label: 'Uplink Ready', value: navigation.depthM < 0.5 ? 'READY' : 'INHIBITED' },
      ],
      documentationRef: 'Handbook §2.6, §7.4 & Chapter 9',
    },
    {
      id: 'propulsion_aft',
      name: '8. Propulsion Stern & Vector Thrusters',
      description: 'Dual Blue Robotics T200 subsea thrusters driven by Basic ESC 500 controllers. Provides 10.5 kgf forward thrust for differential surge and zero-radius yaw maneuvers.',
      subsystems: ['2x Blue Robotics T200 Thrusters', '2x Basic ESC 500 (50A BLHeli)', 'Hard-Anodized Aft End-Cap'],
      xPercent: 93,
      yPercent: 50,
      health: 'HEALTHY',
      telemetryFields: [
        { label: 'Left Thruster PWM', value: '1640 μs (Forward)' },
        { label: 'Right Thruster PWM', value: '1640 μs (Forward)' },
        { label: 'Net Thrust Effort', value: '3.8 kgf' },
      ],
      documentationRef: 'Handbook §1.2, §4.3 & §4.4',
    },
  ];

  const currentRegion = regions.find((r) => r.id === selectedRegionId) || regions[0];

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Box className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              AUSS SUBMARINE DIGITAL TWIN & COMPONENT REGIONS
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Hull: AUSS-AUV-01 • Overall Length: 1200 mm • Hull OD: 120 mm • Primary Reference: Reference Image 1 Panel 3
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <span className="text-[10px] font-mono text-amber-300 bg-amber-950/60 border border-amber-500/40 px-2.5 py-1 rounded">
            ENGINEERING SCHEMATIC VISUALIZATION (NOT A CAD PRODUCTION DRAWING)
          </span>
        </div>
      </div>

      {/* Main Cutaway Layout */}
      <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-4 shadow-md space-y-4">
        {/* Cutaway Canvas Container */}
        <div className="relative w-full h-[360px] bg-naval-950 rounded-lg border border-naval-800 overflow-hidden flex items-center justify-center p-4">
          {/* Submarine Image from Reference 1 */}
          <img
            src={ref1Img}
            alt="AUSS Submarine Cutaway Layout"
            className="w-full h-full object-contain filter drop-shadow-[0_0_20px_rgba(0,240,255,0.2)]"
          />

          {/* Interactive Inspection Hotspot Pins */}
          {regions.map((region) => {
            const isSelected = selectedRegionId === region.id;
            return (
              <button
                key={region.id}
                onClick={() => setSelectedRegionId(region.id)}
                style={{ left: `${region.xPercent}%`, top: `${region.yPercent}%` }}
                className={`absolute -translate-x-1/2 -translate-y-1/2 transition-all duration-200 z-10 ${
                  isSelected ? 'scale-125 z-20' : 'hover:scale-110 opacity-80'
                }`}
                title={region.name}
              >
                <div className="relative flex items-center justify-center">
                  <span className={`w-6 h-6 rounded-full flex items-center justify-center border font-mono text-[10px] font-bold shadow-lg ${
                    isSelected
                      ? 'bg-cyan-tactical text-naval-950 border-white shadow-tactical-cyan animate-bounce'
                      : 'bg-naval-900/90 text-cyan-300 border-cyan-500/60'
                  }`}>
                    {region.id === 'nose_sonar' ? '1' :
                     region.id === 'camera_lights' ? '2' :
                     region.id === 'nav_sensors' ? '3' :
                     region.id === 'electronics_bay' ? '4' :
                     region.id === 'battery_bay' ? '5' :
                     region.id === 'ballast_system' ? '6' :
                     region.id === 'satcom_mast' ? '7' : '8'}
                  </span>
                  {isSelected && (
                    <span className="w-8 h-8 rounded-full border border-cyan-400 absolute animate-ping pointer-events-none" />
                  )}
                </div>
              </button>
            );
          })}
        </div>

        {/* Region Selector Quick Bar */}
        <div className="flex overflow-x-auto space-x-1.5 p-1 bg-naval-950 rounded border border-naval-750 font-mono text-xs">
          {regions.map((reg, idx) => (
            <button
              key={reg.id}
              onClick={() => setSelectedRegionId(reg.id)}
              className={`px-3 py-1.5 rounded whitespace-nowrap transition-colors flex items-center space-x-1.5 ${
                selectedRegionId === reg.id
                  ? 'bg-cyan-600 text-white font-bold shadow-tactical-cyan'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              <span>{idx + 1}.</span>
              <span>{reg.name.split('. ')[1] || reg.name}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Selected Region Detailed Inspection Panel */}
      {currentRegion && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          {/* Subsystems & Description (7 cols) */}
          <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-3 shadow-md font-mono text-xs">
            <div className="flex items-center justify-between border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-sm">{currentRegion.name}</span>
              <span className="text-[10px] text-emerald-400 font-bold bg-emerald-950/60 px-2 py-0.5 rounded border border-emerald-500/40">
                {currentRegion.health}
              </span>
            </div>

            <p className="font-sans text-xs text-slate-300 leading-relaxed">
              {currentRegion.description}
            </p>

            <div className="p-3 bg-naval-950 rounded border border-naval-750 space-y-2">
              <span className="text-cyan-tactical font-bold text-xs block">INSTALLED HARDWARE SUBSYSTEMS:</span>
              <div className="space-y-1 text-slate-200 text-[11px]">
                {currentRegion.subsystems.map((sub, i) => (
                  <div key={i} className="flex items-center space-x-2">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 flex-shrink-0" />
                    <span>{sub}</span>
                  </div>
                ))}
              </div>
            </div>

            <div className="text-[10px] text-slate-400 pt-1">
              Handbook Reference: <strong className="text-cyan-300">{currentRegion.documentationRef}</strong>
            </div>
          </div>

          {/* Telemetry Telemetry Fields (5 cols) */}
          <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-3 shadow-md font-mono text-xs">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-2 flex items-center space-x-1.5">
              <Zap className="w-4 h-4 text-cyan-tactical" />
              <span>LIVE REGION TELEMETRY VALUES</span>
            </h3>

            <div className="space-y-2">
              {currentRegion.telemetryFields.map((field, idx) => (
                <div key={idx} className="p-2.5 rounded bg-naval-850 border border-naval-750 flex justify-between items-center">
                  <span className="text-slate-400 text-[11px]">{field.label}:</span>
                  <span className="text-white font-bold text-xs">{field.value}</span>
                </div>
              ))}
            </div>

            <div className="p-2.5 rounded bg-naval-950 border border-naval-750 text-[10px] text-slate-400 leading-snug">
              Note: Sensor health and operational parameters reflect current live simulation state.
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

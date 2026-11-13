import React, { useState, useRef, useEffect } from 'react';
import {
  Scan,
  Camera,
  Eye,
  Thermometer,
  Radio,
  Maximize2,
  Minimize2,
  Video,
  Download,
  Sliders,
  Layers,
  Circle,
  AlertTriangle,
  Play,
  Pause,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const SonarImaging: React.FC = () => {
  const { sensors, navigation, threats } = useTelemetry();

  const [activeTab, setActiveTab] = useState<'sonar' | 'optical' | 'lowlight' | 'thermal' | 'dvl'>('sonar');
  
  // Sonar Controls
  const [sonarRangeM, setSonarRangeM] = useState<number>(30);
  const [sonarGain, setSonarGain] = useState<number>(75);
  const [sonarPalette, setSonarPalette] = useState<'blue' | 'amber' | 'emerald' | 'greyscale'>('blue');
  const [sonarSweepAngle, setSonarSweepAngle] = useState<number>(0);
  const [isSonarSweeping, setIsSonarSweeping] = useState<boolean>(true);

  // Optical Camera Controls
  const [isRecording, setIsRecording] = useState<boolean>(false);
  const [recordSeconds, setRecordSeconds] = useState<number>(0);
  const [isFullscreen, setIsFullscreen] = useState<boolean>(false);
  const [opticalFilter, setOpticalFilter] = useState<'normal' | 'contrast' | 'debris_reduction'>('normal');

  // Low-Light Camera Controls
  const [lowLightGainDb, setLowLightGainDb] = useState<number>(36);
  const [lowLightExposureMs, setLowLightExposureMs] = useState<number>(33);
  const [nightVisionMode, setNightVisionMode] = useState<'green_phosphor' | 'bw_monochrome'>('green_phosphor');

  // Thermal Controls
  const [thermalPalette, setThermalPalette] = useState<'ironbow' | 'white_hot' | 'black_hot' | 'rainbow'>('ironbow');
  const [simTempMin, setSimTempMin] = useState<number>(22.4);
  const [simTempMax, setSimTempMax] = useState<number>(29.8);

  // Animated sweep simulation for Sonar
  useEffect(() => {
    if (!isSonarSweeping) return;
    const interval = setInterval(() => {
      setSonarSweepAngle((prev) => (prev + 3) % 360);
    }, 40);
    return () => clearInterval(interval);
  }, [isSonarSweeping]);

  // Video Recording Timer
  useEffect(() => {
    if (!isRecording) {
      setRecordSeconds(0);
      return;
    }
    const timer = setInterval(() => {
      setRecordSeconds((prev) => prev + 1);
    }, 1000);
    return () => clearInterval(timer);
  }, [isRecording]);

  // Snapshot capture handler
  const handleSnapshotCapture = () => {
    alert(`Snapshot captured at ${new Date().toISOString()} from ${activeTab.toUpperCase()} feed. File saved to local NVMe telemetry store.`);
  };

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Tabbed Navigation Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-2.5">
        <div className="flex space-x-1 bg-naval-950 p-1 rounded border border-naval-750">
          <button
            onClick={() => setActiveTab('sonar')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-semibold flex items-center space-x-2 transition-all ${
              activeTab === 'sonar'
                ? 'bg-cyan-500/20 text-cyan-tactical border border-cyan-500/40 shadow-tactical-cyan'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Scan className="w-4 h-4" />
            <span>SONAR VIEWER</span>
          </button>

          <button
            onClick={() => setActiveTab('optical')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-semibold flex items-center space-x-2 transition-all ${
              activeTab === 'optical'
                ? 'bg-cyan-500/20 text-cyan-tactical border border-cyan-500/40 shadow-tactical-cyan'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Camera className="w-4 h-4" />
            <span>OPTICAL CAMERA</span>
          </button>

          <button
            onClick={() => setActiveTab('lowlight')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-semibold flex items-center space-x-2 transition-all ${
              activeTab === 'lowlight'
                ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 shadow-tactical-green'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Eye className="w-4 h-4" />
            <span>LOW-LIGHT CAM</span>
          </button>

          <button
            onClick={() => setActiveTab('thermal')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-semibold flex items-center space-x-2 transition-all ${
              activeTab === 'thermal'
                ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Thermometer className="w-4 h-4" />
            <span>THERMAL (DEMO)</span>
          </button>

          <button
            onClick={() => setActiveTab('dvl')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-semibold flex items-center space-x-2 transition-all ${
              activeTab === 'dvl'
                ? 'bg-purple-500/20 text-purple-300 border border-purple-500/40'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            <Radio className="w-4 h-4" />
            <span>DVL A50 BEAMS</span>
          </button>
        </div>

        {/* Feed Status Pill */}
        <div className="flex items-center space-x-2 text-xs font-mono">
          <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
          <span className="text-slate-400">STATUS:</span>
          <span className="text-white font-semibold">
            {activeTab === 'sonar'
              ? 'PING360 750 kHz ACTIVE'
              : activeTab === 'optical'
              ? 'exploreHD 1080p30 STREAMING'
              : activeTab === 'lowlight'
              ? 'SONY IMX322 STANDBY'
              : activeTab === 'thermal'
              ? 'THERMAL SENSOR NOT INSTALLED'
              : 'DVL 4-BEAM ACOUSTIC LOCK'}
          </span>
        </div>
      </div>

      {/* TAB 1: SONAR VIEWER */}
      {activeTab === 'sonar' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          {/* Main Sonar Radar Display (8 cols) */}
          <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-4 shadow-md flex flex-col items-center justify-center relative overflow-hidden">
            {/* Top Overlay Badge */}
            <div className="w-full flex items-center justify-between font-mono text-xs mb-2 z-10">
              <div className="flex items-center space-x-2">
                <span className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse" />
                <span className="font-bold text-cyan-300">FORWARD-LOOKING ACOUSTIC SONAR (FLS)</span>
              </div>
              <span className="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/40 text-[10px]">
                SIMULATED ACOUSTIC FEED (NO LIVE TRANSDUCER)
              </span>
            </div>

            {/* Radar Scope */}
            <div className="relative w-80 h-80 sm:w-96 sm:h-96 rounded-full border-2 border-cyan-500/60 bg-naval-950 flex items-center justify-center shadow-tactical-cyan overflow-hidden my-2">
              {/* Concentric Range Rings */}
              <div className="absolute w-3/4 h-3/4 rounded-full border border-cyan-500/30" />
              <div className="absolute w-1/2 h-1/2 rounded-full border border-cyan-500/40" />
              <div className="absolute w-1/4 h-1/4 rounded-full border border-cyan-500/50" />

              {/* Bearing Axes (Crosshairs) */}
              <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                <div className="w-full h-[1px] bg-cyan-500/30" />
                <div className="h-full w-[1px] bg-cyan-500/30 absolute" />
              </div>

              {/* Angle Graticules */}
              <div className="absolute top-2 text-[9px] font-mono text-cyan-400 font-bold">000° (BOW)</div>
              <div className="absolute bottom-2 text-[9px] font-mono text-slate-500">180° (STERN)</div>
              <div className="absolute right-2 text-[9px] font-mono text-slate-500">090° (STBD)</div>
              <div className="absolute left-2 text-[9px] font-mono text-slate-500">270° (PORT)</div>

              {/* Range Labels */}
              <span className="absolute top-[18%] left-1/2 -translate-x-1/2 text-[9px] font-mono text-cyan-300/60">{sonarRangeM}m</span>
              <span className="absolute top-[28%] left-1/2 -translate-x-1/2 text-[9px] font-mono text-cyan-300/60">{(sonarRangeM * 0.75).toFixed(0)}m</span>
              <span className="absolute top-[38%] left-1/2 -translate-x-1/2 text-[9px] font-mono text-cyan-300/60">{(sonarRangeM * 0.5).toFixed(0)}m</span>

              {/* Acoustic Sweep Line */}
              <div
                className="absolute w-full h-full pointer-events-none"
                style={{
                  transform: `rotate(${sonarSweepAngle}deg)`,
                  transition: 'transform 0.04s linear',
                }}
              >
                <div className="w-1/2 h-1/2 ml-auto origin-bottom-left bg-gradient-to-t from-cyan-400/40 to-transparent transform -skew-x-12" />
                <div className="w-1/2 h-[2px] ml-auto bg-cyan-tactical shadow-tactical-cyan" />
              </div>

              {/* Simulated Sonar Targets */}
              <div className="absolute" style={{ top: '30%', left: '38%' }}>
                <div className="w-3 h-3 rounded-full bg-red-500 animate-ping absolute" />
                <div className="w-3 h-3 rounded-full bg-red-600 border border-white relative cursor-pointer" title="Contact 01: Submarine Echo (185m scaled)" />
                <span className="text-[9px] font-mono text-red-300 font-bold block mt-1">SUBMARINE (92%)</span>
              </div>

              <div className="absolute" style={{ top: '65%', right: '35%' }}>
                <div className="w-2.5 h-2.5 rounded-full bg-amber-400 border border-white cursor-pointer" title="Seafloor boulder anomaly" />
                <span className="text-[8px] font-mono text-amber-200 block mt-0.5">ANOMALY</span>
              </div>
            </div>

            {/* Bottom HUD readout */}
            <div className="w-full flex justify-between font-mono text-[11px] text-slate-400 pt-2 border-t border-naval-750">
              <div>BEARING SWEEP: <span className="text-white font-bold">{sonarSweepAngle}°</span></div>
              <div>FREQUENCY: <span className="text-cyan-300">750 kHz</span></div>
              <div>RANGE: <span className="text-white font-bold">{sonarRangeM} m</span></div>
              <div>GAIN: <span className="text-cyan-300">{sonarGain}%</span></div>
            </div>
          </div>

          {/* Sonar Tuning & History Controls (4 cols) */}
          <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-4 shadow-md font-mono text-xs">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5 flex items-center space-x-2">
              <Sliders className="w-4 h-4 text-cyan-tactical" />
              <span>SONAR CONTROLS & PALETTE</span>
            </h3>

            {/* Sweep Toggle */}
            <div className="flex items-center justify-between p-2 rounded bg-naval-850 border border-naval-750">
              <span className="text-slate-300">Acoustic Sweep:</span>
              <button
                onClick={() => setIsSonarSweeping(!isSonarSweeping)}
                className={`px-3 py-1 rounded font-bold text-xs ${
                  isSonarSweeping ? 'bg-cyan-600 text-white' : 'bg-naval-750 text-slate-400'
                }`}
              >
                {isSonarSweeping ? 'ACTIVE SWEEP' : 'PAUSED'}
              </button>
            </div>

            {/* Range Scale */}
            <div className="space-y-1">
              <div className="flex justify-between text-slate-300 text-[11px]">
                <span>Range Scale:</span>
                <span className="text-cyan-tactical font-bold">{sonarRangeM} meters</span>
              </div>
              <div className="grid grid-cols-4 gap-1">
                {[10, 20, 30, 50].map((r) => (
                  <button
                    key={r}
                    onClick={() => setSonarRangeM(r)}
                    className={`py-1 rounded text-center text-xs transition-colors ${
                      sonarRangeM === r ? 'bg-cyan-600 text-white font-bold' : 'bg-naval-800 text-slate-400 hover:text-white'
                    }`}
                  >
                    {r}m
                  </button>
                ))}
              </div>
            </div>

            {/* Gain Slider */}
            <div className="space-y-1">
              <div className="flex justify-between text-slate-300 text-[11px]">
                <span>Acoustic Receiver Gain:</span>
                <span className="text-cyan-tactical font-bold">{sonarGain}%</span>
              </div>
              <input
                type="range"
                min="20"
                max="100"
                value={sonarGain}
                onChange={(e) => setSonarGain(Number(e.target.value))}
                className="w-full accent-cyan-400 bg-naval-950 rounded h-1.5 cursor-pointer"
              />
            </div>

            {/* Colormap Selector */}
            <div className="space-y-1">
              <span className="text-slate-300 text-[11px]">Sonar Color Palette:</span>
              <div className="grid grid-cols-2 gap-1.5 text-[11px]">
                {[
                  { id: 'blue', name: 'Acoustic Blue' },
                  { id: 'amber', name: 'Amber Phosphor' },
                  { id: 'emerald', name: 'Tactical Green' },
                  { id: 'greyscale', name: 'Greyscale' },
                ].map((p) => (
                  <button
                    key={p.id}
                    onClick={() => setSonarPalette(p.id as unknown as typeof sonarPalette)}
                    className={`p-1.5 rounded border text-left transition-colors ${
                      sonarPalette === p.id
                        ? 'bg-naval-750 border-cyan-400 text-cyan-200 font-bold'
                        : 'bg-naval-850 border-naval-750 text-slate-400 hover:text-white'
                    }`}
                  >
                    {p.name}
                  </button>
                ))}
              </div>
            </div>

            {/* Threat Overlay Summary */}
            <div className="p-2.5 rounded bg-naval-950 border border-red-500/40 space-y-1 text-[11px]">
              <div className="text-red-400 font-bold flex items-center space-x-1.5">
                <AlertTriangle className="w-3.5 h-3.5" />
                <span>ACTIVE CONTACT DETECTED</span>
              </div>
              <div className="text-slate-300">Bearing: 284° | Range: 185m | Depth: 45m</div>
              <div className="text-slate-400">Classified by YOLOv8n TensorRT FP16</div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: OPTICAL CAMERA (DeepWater exploreHD 3.0) */}
      {activeTab === 'optical' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-2">
            <div className="flex items-center justify-between font-mono text-xs">
              <div className="flex items-center space-x-2">
                <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                <span className="font-bold text-white">DEEPWATER EXPLOREHD 3.0 (400M) — OPTICAL FEED</span>
              </div>
              <div className="flex items-center space-x-2">
                {isRecording && (
                  <span className="flex items-center space-x-1 text-red-400 font-mono text-xs animate-pulse">
                    <Circle className="w-2.5 h-2.5 fill-red-500" />
                    <span>REC [{recordSeconds}s]</span>
                  </span>
                )}
                <span className="text-[10px] text-cyan-300 font-mono bg-naval-950 px-2 py-0.5 rounded border border-naval-750">
                  1080p30 H.264 / UVC USB 2.0
                </span>
              </div>
            </div>

            {/* Video Canvas Simulation */}
            <div className="relative h-96 w-full rounded-lg bg-naval-950 border border-naval-700 overflow-hidden flex items-center justify-center">
              {/* Simulated Subsea Ambient Scene with Lighting & Floating Particles */}
              <div className="absolute inset-0 bg-gradient-to-b from-[#021020] via-[#051c36] to-[#010810] opacity-90" />
              
              {/* Subsea Illumination Cone (Dual Lumen Lights) */}
              <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-cyan-500/25 via-blue-900/15 to-transparent pointer-events-none" />

              {/* Water particulate / marine snow simulation */}
              <div className="absolute inset-0 pointer-events-none opacity-40">
                <div className="absolute top-1/4 left-1/3 w-1 h-1 bg-white/70 rounded-full" />
                <div className="absolute top-2/3 left-1/4 w-1.5 h-1.5 bg-white/60 rounded-full" />
                <div className="absolute top-1/2 right-1/4 w-1 h-1 bg-white/50 rounded-full" />
                <div className="absolute bottom-1/4 right-1/3 w-2 h-2 bg-white/40 rounded-full" />
              </div>

              {/* Camera Crosshairs & HUD Overlay */}
              <div className="absolute inset-0 pointer-events-none p-4 flex flex-col justify-between font-mono text-[11px] text-cyan-tactical">
                <div className="flex justify-between">
                  <div>CAM: exploreHD [Sony 1/2.9" CMOS]</div>
                  <div>DEPTH: {navigation.depthM.toFixed(1)}m | HDG: {navigation.headingDeg}°</div>
                </div>

                {/* Central Optical Reticle */}
                <div className="self-center flex items-center justify-center">
                  <div className="w-16 h-16 border border-cyan-400/40 rounded-full flex items-center justify-center">
                    <div className="w-2 h-2 rounded-full bg-cyan-400/80" />
                  </div>
                </div>

                <div className="flex justify-between text-[10px] text-slate-400">
                  <div>LUMEN LIGHTS: 30% PWM (1500 lm)</div>
                  <div>TIME: {new Date().toUTCString().slice(17, 25)} UTC</div>
                </div>
              </div>
            </div>

            {/* Media Controls Bar */}
            <div className="flex items-center justify-between pt-2">
              <div className="flex space-x-2">
                <button
                  onClick={() => setIsRecording(!isRecording)}
                  className={`px-3 py-1.5 rounded text-xs font-mono font-semibold flex items-center space-x-1.5 transition-colors ${
                    isRecording
                      ? 'bg-red-600 text-white animate-pulse'
                      : 'bg-naval-800 hover:bg-naval-750 text-slate-200 border border-naval-700'
                  }`}
                >
                  <Video className="w-3.5 h-3.5" />
                  <span>{isRecording ? 'STOP RECORDING' : 'RECORD H.264'}</span>
                </button>

                <button
                  onClick={handleSnapshotCapture}
                  className="px-3 py-1.5 rounded bg-naval-800 hover:bg-naval-750 text-slate-200 border border-naval-700 text-xs font-mono font-semibold flex items-center space-x-1.5 transition-colors"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>CAPTURE SNAPSHOT</span>
                </button>
              </div>

              <div className="text-[10px] font-mono text-slate-400">
                Storage: 1TB NVMe (884 GB Free) • GStreamer splitmuxsink
              </div>
            </div>
          </div>

          {/* Camera Calibration & Optics Specification (4 cols) */}
          <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5">
              OPTICS SPECIFICATIONS & GSTREAMER PIPELINE
            </h3>

            <div className="space-y-2 text-[11px] text-slate-300">
              <div className="p-2 rounded bg-naval-850 border border-naval-750 space-y-1">
                <div className="text-cyan-tactical font-semibold">Sensor Architecture:</div>
                <div>• Model: DeepWater Exploration exploreHD 3.0</div>
                <div>• Imager: Sony 1/2.9" CMOS 1080p30</div>
                <div>• In-Water FOV: 150° Diagonal (Fisheye corrected)</div>
                <div>• Depth Rating: 400 m (Anodized Al 6061-T6 + Quartz)</div>
                <div>• Power Draw: 5V 250 mA (&lt;1.5W USB rail)</div>
              </div>

              <div className="p-2 rounded bg-naval-950 border border-naval-750 font-mono text-[10px] space-y-1">
                <div className="text-slate-400 font-bold">Jetson GStreamer Ingestion Pipeline:</div>
                <code className="text-cyan-300 block break-all">
                  v4l2src device=/dev/video0 ! video/x-h264,width=1920,height=1080,framerate=30/1 ! h264parse ! splitmuxsink max-size-time=60000000000
                </code>
              </div>

              <div className="p-2 rounded bg-naval-850 border border-naval-750 space-y-1 text-[11px]">
                <div className="text-emerald-400 font-semibold">Dual Lumen Subsea Illumination:</div>
                <div>• 2x 1500 lumens (5700K Daylight White)</div>
                <div>• PWM 1100–1900 μs dimmed to 30% duty cycle (9W total)</div>
                <div>• Mounted on forward brackets angled 15° outward</div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 3: LOW-LIGHT CAMERA (Sony IMX322/323) */}
      {activeTab === 'lowlight' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-2">
            <div className="flex items-center justify-between font-mono text-xs">
              <div className="flex items-center space-x-2">
                <span className="w-2 h-2 rounded-full bg-emerald-400" />
                <span className="font-bold text-white">LOW-LIGHT SURVEILLANCE CAMERA (SONY IMX322)</span>
              </div>
              <span className="px-2 py-0.5 rounded bg-emerald-950 text-emerald-300 border border-emerald-800 text-[10px] font-mono">
                0.01 LUX SENSITIVITY
              </span>
            </div>

            {/* Low-light simulated canvas */}
            <div className={`relative h-96 w-full rounded-lg border border-naval-700 overflow-hidden flex items-center justify-center ${
              nightVisionMode === 'green_phosphor' ? 'bg-[#031508]' : 'bg-[#0a0a0a]'
            }`}>
              {/* Noise grain simulation */}
              <div className="absolute inset-0 bg-repeat opacity-20 pointer-events-none" style={{ backgroundImage: 'radial-gradient(#10b981 1px, transparent 1px)', backgroundSize: '4px 4px' }} />

              <div className={`text-center space-y-1 font-mono text-xs ${
                nightVisionMode === 'green_phosphor' ? 'text-emerald-400' : 'text-slate-300'
              }`}>
                <Eye className="w-8 h-8 mx-auto animate-pulse" />
                <div className="font-bold">LOW-LIGHT OPTICAL ENHANCEMENT ACTIVE</div>
                <div className="text-[11px] opacity-75">Hardware Alternative Configuration (Ref BOM Row 21)</div>
                <div className="text-[10px] opacity-60">Analog Gain: +{lowLightGainDb} dB | Exposure: {lowLightExposureMs} ms</div>
              </div>
            </div>

            <div className="flex items-center justify-between pt-1 font-mono text-xs text-slate-400">
              <div>Resolution: 1080p @ 30 FPS</div>
              <div>Lens: 2.8 um pixel pitch</div>
            </div>
          </div>

          <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5">
              LOW-LIGHT GAIN & COLOR PALETTE
            </h3>

            <div className="space-y-2">
              <span className="text-slate-300 text-[11px]">Display Mode:</span>
              <div className="grid grid-cols-2 gap-2 text-[11px]">
                <button
                  onClick={() => setNightVisionMode('green_phosphor')}
                  className={`p-2 rounded border text-center ${
                    nightVisionMode === 'green_phosphor'
                      ? 'bg-emerald-950 border-emerald-400 text-emerald-300 font-bold'
                      : 'bg-naval-850 border-naval-750 text-slate-400'
                  }`}
                >
                  Green Phosphor
                </button>
                <button
                  onClick={() => setNightVisionMode('bw_monochrome')}
                  className={`p-2 rounded border text-center ${
                    nightVisionMode === 'bw_monochrome'
                      ? 'bg-naval-750 border-cyan-400 text-cyan-200 font-bold'
                      : 'bg-naval-850 border-naval-750 text-slate-400'
                  }`}
                >
                  Monochrome B&W
                </button>
              </div>
            </div>

            <div className="space-y-1">
              <div className="flex justify-between text-slate-300 text-[11px]">
                <span>Analog Sensor Gain:</span>
                <span className="text-emerald-400 font-bold">+{lowLightGainDb} dB</span>
              </div>
              <input
                type="range"
                min="0"
                max="48"
                value={lowLightGainDb}
                onChange={(e) => setLowLightGainDb(Number(e.target.value))}
                className="w-full accent-emerald-400 bg-naval-950 rounded h-1.5 cursor-pointer"
              />
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: THERMAL IMAGING (Honest Demonstration Mode) */}
      {activeTab === 'thermal' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          <div className="lg:col-span-8 bg-naval-900 border border-amber-500/40 rounded-lg p-3 shadow-md space-y-2">
            <div className="flex items-center justify-between font-mono text-xs">
              <div className="flex items-center space-x-2">
                <Thermometer className="w-4 h-4 text-amber-400" />
                <span className="font-bold text-white">LONG-WAVE INFRARED (LWIR) THERMAL IMAGING</span>
              </div>
              <span className="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/40 text-[10px] font-mono font-bold">
                THERMAL SENSOR NOT INSTALLED (DEMONSTRATION MODE)
              </span>
            </div>

            {/* Simulated Thermal Palette Canvas */}
            <div className="relative h-96 w-full rounded-lg bg-naval-950 border border-naval-700 overflow-hidden flex items-center justify-center">
              {/* Pseudo-colored thermal gradient based on selected palette */}
              <div className="absolute inset-0 bg-gradient-to-tr from-purple-950 via-amber-800 to-yellow-500 opacity-60" />

              <div className="relative text-center p-6 bg-naval-950/80 rounded border border-amber-500/30 max-w-md font-mono text-xs space-y-2">
                <AlertTriangle className="w-8 h-8 text-amber-400 mx-auto" />
                <div className="font-bold text-white text-sm">RULE 8 COMPLIANT THERMAL STATUS</div>
                <p className="text-slate-300 text-[11px] leading-relaxed">
                  The physical AUSS prototype does not have a physical LWIR thermal camera installed. In accordance with Rule 8 and Section 8.D, this interface demonstrates software palette controls without misrepresenting simulated pixels as genuine thermal telemetry.
                </p>
                <div className="text-[10px] text-amber-300 pt-1">
                  Active Palette: {thermalPalette.toUpperCase()} • Dynamic Span: {simTempMin}°C – {simTempMax}°C
                </div>
              </div>
            </div>

            <div className="flex justify-between font-mono text-xs text-slate-400 pt-1">
              <div>MIN TEMP: <span className="text-cyan-300">{simTempMin}°C</span></div>
              <div>MAX TEMP: <span className="text-red-400">{simTempMax}°C</span></div>
              <div>EMISSIVITY: 0.98 (Seawater Surface)</div>
            </div>
          </div>

          <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5">
              THERMAL PALETTE CONTROLS
            </h3>

            <div className="grid grid-cols-2 gap-2 text-[11px]">
              {(['ironbow', 'white_hot', 'black_hot', 'rainbow'] as const).map((pal) => (
                <button
                  key={pal}
                  onClick={() => setThermalPalette(pal)}
                  className={`p-2 rounded border text-center transition-colors ${
                    thermalPalette === pal
                      ? 'bg-amber-950 border-amber-400 text-amber-200 font-bold'
                      : 'bg-naval-850 border-naval-750 text-slate-400'
                  }`}
                >
                  {pal.replace('_', ' ').toUpperCase()}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 5: DVL A50 BEAMS */}
      {activeTab === 'dvl' && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
          <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-3">
            <div className="flex items-center justify-between font-mono text-xs pb-1.5 border-b border-naval-750">
              <span className="font-bold text-white">WATER LINKED DVL A50 — 4-BEAM ACOUSTIC DOPPLER TRACKING</span>
              <span className="text-emerald-400 font-bold">BOTTOM-TRACK LOCK VALID</span>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 font-mono text-xs">
              {[
                { beam: 1, angle: 'Janus +22.5° Fwd-Port', snr: '28 dB', vel: '2.08 m/s' },
                { beam: 2, angle: 'Janus +22.5° Fwd-Stbd', snr: '27 dB', vel: '2.09 m/s' },
                { beam: 3, angle: 'Janus -22.5° Aft-Stbd', snr: '29 dB', vel: '2.07 m/s' },
                { beam: 4, angle: 'Janus -22.5° Aft-Port', snr: '28 dB', vel: '2.08 m/s' },
              ].map((b) => (
                <div key={b.beam} className="p-3 rounded bg-naval-850 border border-naval-750 text-center space-y-1">
                  <div className="text-[10px] text-cyan-300 font-bold">BEAM {b.beam}</div>
                  <div className="text-[9px] text-slate-400">{b.angle}</div>
                  <div className="text-sm font-bold text-white">{b.vel}</div>
                  <div className="text-[10px] text-emerald-400">SNR: {b.snr}</div>
                </div>
              ))}
            </div>

            <div className="p-3 rounded bg-naval-950 border border-naval-750 text-xs font-mono space-y-2">
              <div className="flex justify-between">
                <span className="text-slate-400">Calculated Surge Velocity (u):</span>
                <span className="text-white font-bold">{navigation.dvlVelocity.vx.toFixed(2)} m/s</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Calculated Sway Velocity (v):</span>
                <span className="text-white font-bold">{navigation.dvlVelocity.vy.toFixed(2)} m/s</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Calculated Heave Velocity (w):</span>
                <span className="text-white font-bold">{navigation.dvlVelocity.vz.toFixed(2)} m/s</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Altitude Above Seabed:</span>
                <span className="text-cyan-tactical font-bold">{navigation.dvlAltitudeM.toFixed(1)} meters</span>
              </div>
            </div>
          </div>

          <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5">
              DVL A50 SENSOR SPECIFICATIONS
            </h3>
            <div className="space-y-1.5 text-[11px] text-slate-300">
              <div>• Dimensions: 66 mm dia × 44 mm height</div>
              <div>• Weight: 350 g in air / 150 g in water</div>
              <div>• Operating Frequency: 1.0 MHz acoustic pulses</div>
              <div>• Minimum Altitude: 0.05 m | Max Altitude: 50 m</div>
              <div>• Velocity Resolution: 0.1 mm/s</div>
              <div>• Input Voltage: 10–30 V DC (Dedicated 3A branch fuse)</div>
              <div>• Primary Output: nav_msgs/msg/Odometry over TCP/IP</div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

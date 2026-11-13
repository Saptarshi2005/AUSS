import React, { useState, useEffect, useRef } from 'react';
import {
  Camera,
  Video,
  Download,
  Crosshair,
  Sliders,
  Sun,
  Eye,
  CheckCircle2,
  AlertCircle,
  Play,
  Square,
  Maximize2,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const CameraSurveillance: React.FC = () => {
  const { navigation, threats } = useTelemetry();

  const [activeCam, setActiveCam] = useState<'CAM_FWD' | 'CAM_DOWN'>('CAM_FWD');
  const [isRecording, setIsRecording] = useState(false);
  const [strobeBrightness, setStrobeBrightness] = useState(65);
  const [showAiBoxes, setShowAiBoxes] = useState(true);
  const [showHud, setShowHud] = useState(true);
  const [snapshotAlert, setSnapshotAlert] = useState<string | null>(null);

  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  // Animated underwater camera feed generator
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let frameId: number;
    let t = 0;

    const render = () => {
      t += 0.03;
      const width = canvas.width;
      const height = canvas.height;

      // Dark underwater greenish-blue gradient
      const grad = ctx.createLinearGradient(0, 0, 0, height);
      grad.addColorStop(0, '#041624');
      grad.addColorStop(1, '#020b14');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, width, height);

      // Light cone from LED strobe illumination
      const coneGrad = ctx.createRadialGradient(
        width / 2, height / 2, 40,
        width / 2, height / 2, 280
      );
      const strobeAlpha = (strobeBrightness / 100) * 0.35;
      coneGrad.addColorStop(0, `rgba(180, 240, 255, ${strobeAlpha})`);
      coneGrad.addColorStop(1, 'rgba(0, 30, 50, 0)');
      ctx.fillStyle = coneGrad;
      ctx.beginPath();
      ctx.arc(width / 2, height / 2, 280, 0, Math.PI * 2);
      ctx.fill();

      // Particulate marine snow particles drifting
      ctx.fillStyle = 'rgba(255, 255, 255, 0.25)';
      for (let i = 0; i < 35; i++) {
        const px = ((i * 37 + Math.sin(t + i) * 20) % width);
        const py = ((i * 29 + t * 15) % height);
        const sz = (i % 3) + 1;
        ctx.beginPath();
        ctx.arc(px, py, sz, 0, Math.PI * 2);
        ctx.fill();
      }

      // Simulated Underwater Object (Submerged diver silhouette in distance)
      if (activeCam === 'CAM_FWD') {
        const objX = width / 2 + Math.sin(t * 0.5) * 25;
        const objY = height / 2 - 20 + Math.cos(t * 0.5) * 10;

        // Silhouette
        ctx.fillStyle = 'rgba(10, 25, 40, 0.7)';
        ctx.beginPath();
        ctx.ellipse(objX, objY, 32, 14, 0.1, 0, Math.PI * 2);
        ctx.ellipse(objX - 25, objY + 4, 18, 6, 0.4, 0, Math.PI * 2);
        ctx.fill();

        // AI Bounding Box overlay if enabled
        if (showAiBoxes) {
          ctx.strokeStyle = '#ef4444';
          ctx.lineWidth = 2;
          ctx.strokeRect(objX - 45, objY - 30, 90, 65);

          ctx.fillStyle = '#ef4444';
          ctx.font = 'bold 10px monospace';
          ctx.fillText('DIVER 0.82 (DET-NO-005)', objX - 45, objY - 35);

          // Range tag
          ctx.fillStyle = '#fca5a5';
          ctx.font = '9px monospace';
          ctx.fillText('RANGE: 26.8m · BEARING: -20.2°', objX - 45, objY + 48);
        }
      } else {
        // Downward camera: seabed sand ripples
        ctx.strokeStyle = 'rgba(0, 200, 220, 0.12)';
        ctx.lineWidth = 3;
        for (let y = 100; y < height; y += 40) {
          ctx.beginPath();
          ctx.moveTo(0, y + Math.sin(t + y * 0.05) * 10);
          ctx.bezierCurveTo(
            width * 0.3, y + Math.cos(t) * 15,
            width * 0.7, y - Math.sin(t) * 15,
            width, y + Math.sin(t + y * 0.05) * 10
          );
          ctx.stroke();
        }
      }

      // Tactical Crosshair & HUD Overlay
      if (showHud) {
        ctx.strokeStyle = 'rgba(0, 240, 255, 0.4)';
        ctx.lineWidth = 1;
        // Center crosshair
        const cx = width / 2;
        const cy = height / 2;
        ctx.beginPath();
        ctx.moveTo(cx - 20, cy); ctx.lineTo(cx - 6, cy);
        ctx.moveTo(cx + 6, cy);  ctx.lineTo(cx + 20, cy);
        ctx.moveTo(cx, cy - 20); ctx.lineTo(cx, cy - 6);
        ctx.moveTo(cx, cy + 6);  ctx.lineTo(cx, cy + 20);
        ctx.stroke();

        // Pitch scale bars
        [-40, -20, 20, 40].forEach((offset) => {
          ctx.beginPath();
          ctx.moveTo(cx - 30, cy + offset);
          ctx.lineTo(cx - 15, cy + offset);
          ctx.moveTo(cx + 15, cy + offset);
          ctx.lineTo(cx + 30, cy + offset);
          ctx.stroke();
        });
      }

      frameId = requestAnimationFrame(render);
    };

    render();
    return () => cancelAnimationFrame(frameId);
  }, [activeCam, strobeBrightness, showAiBoxes, showHud]);

  const handleCaptureSnapshot = () => {
    setSnapshotAlert('Optical frame captured & archived to storage/recordings/IMG_20261030_1259.png');
    setTimeout(() => setSnapshotAlert(null), 4000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Camera className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              06 · OPTICAL CAMERA SURVEILLANCE & RECOGNITION HUD
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950/80 border border-purple-500/80 text-purple-300">
              SIMULATED OPTICAL FEED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Primary Feed: Sony IMX477 12.3MP Low-Light Underwater Module · Hardware Strobe: 1500lm Cree LED Array
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => setActiveCam('CAM_FWD')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-bold transition-colors ${
              activeCam === 'CAM_FWD'
                ? 'bg-cyan-600 text-white shadow-tactical-cyan'
                : 'bg-naval-950 text-slate-400 border border-naval-750 hover:text-white'
            }`}
          >
            CAM 1: FORWARD
          </button>
          <button
            onClick={() => setActiveCam('CAM_DOWN')}
            className={`px-3 py-1.5 rounded font-mono text-xs font-bold transition-colors ${
              activeCam === 'CAM_DOWN'
                ? 'bg-cyan-600 text-white shadow-tactical-cyan'
                : 'bg-naval-950 text-slate-400 border border-naval-750 hover:text-white'
            }`}
          >
            CAM 2: SEABED INSPECTION
          </button>
        </div>
      </div>

      {snapshotAlert && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{snapshotAlert}</span>
        </div>
      )}

      {/* Main Video Viewport & Controls */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Video Screen (Left 75%) */}
        <div className="lg:col-span-9 bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md flex flex-col">
          <div className="relative w-full aspect-video bg-black rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            <canvas
              ref={canvasRef}
              width={960}
              height={540}
              className="w-full h-full object-cover"
            />

            {/* Video Top Status Overlay */}
            <div className="absolute top-3 left-3 flex items-center space-x-2 font-mono text-xs">
              <span className="px-2 py-0.5 rounded bg-black/70 border border-naval-700 text-cyan-tactical font-bold">
                {activeCam === 'CAM_FWD' ? 'CAM 1: FWD SONY IMX477' : 'CAM 2: DOWNWARD INSPECTION'}
              </span>
              <span className="px-2 py-0.5 rounded bg-black/70 border border-naval-700 text-slate-300">
                1080p @ 30 FPS · H.265
              </span>
              {isRecording && (
                <span className="px-2 py-0.5 rounded bg-red-950/80 border border-red-500 text-red-300 font-bold flex items-center space-x-1 animate-pulse">
                  <span className="w-2 h-2 rounded-full bg-red-500" />
                  <span>REC</span>
                </span>
              )}
            </div>

            {/* Video Top Right Telemetry HUD */}
            <div className="absolute top-3 right-3 bg-black/70 border border-naval-700 px-3 py-1.5 rounded font-mono text-[11px] text-right space-y-0.5">
              <div className="text-white font-bold">DEPTH: {navigation.depth.toFixed(1)} m</div>
              <div className="text-cyan-tactical">HDG: {navigation.heading.toFixed(1)}°</div>
              <div className="text-slate-400">P/R: {navigation.pitch.toFixed(1)}° / {navigation.roll.toFixed(1)}°</div>
            </div>

            {/* Bottom Controls Bar */}
            <div className="absolute bottom-3 left-3 right-3 flex items-center justify-between bg-black/80 backdrop-blur border border-naval-750 px-3 py-2 rounded font-mono text-xs">
              <div className="flex items-center space-x-3">
                <button
                  onClick={() => setIsRecording(!isRecording)}
                  className={`px-3 py-1 rounded font-bold flex items-center space-x-1.5 transition-colors ${
                    isRecording
                      ? 'bg-red-600 hover:bg-red-500 text-white'
                      : 'bg-naval-800 hover:bg-naval-700 text-slate-200 border border-naval-700'
                  }`}
                >
                  {isRecording ? <Square className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
                  <span>{isRecording ? 'STOP REC' : 'START REC'}</span>
                </button>

                <button
                  onClick={handleCaptureSnapshot}
                  className="px-3 py-1 bg-naval-800 hover:bg-naval-700 border border-naval-700 text-cyan-tactical rounded flex items-center space-x-1.5 transition-colors"
                >
                  <Camera className="w-3.5 h-3.5" />
                  <span>CAPTURE FRAME</span>
                </button>
              </div>

              <div className="flex items-center space-x-4">
                <label className="flex items-center space-x-1.5 text-slate-300 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={showAiBoxes}
                    onChange={(e) => setShowAiBoxes(e.target.checked)}
                    className="rounded bg-naval-950 border-naval-700 text-cyan-500"
                  />
                  <span>AI Detections</span>
                </label>
                <label className="flex items-center space-x-1.5 text-slate-300 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={showHud}
                    onChange={(e) => setShowHud(e.target.checked)}
                    className="rounded bg-naval-950 border-naval-700 text-cyan-500"
                  />
                  <span>HUD Overlay</span>
                </label>
              </div>
            </div>
          </div>
        </div>

        {/* Right Settings & Lighting Panel (Right 25%) */}
        <div className="lg:col-span-3 space-y-4">
          <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-1.5">
              STROBE & ILLUMINATION CONTROL
            </h3>

            <div className="space-y-2">
              <div className="flex justify-between text-[11px]">
                <span className="text-slate-400">LED Strobe Array:</span>
                <span className="text-cyan-tactical font-bold">{strobeBrightness}% (975 lm)</span>
              </div>
              <input
                type="range"
                min="0"
                max="100"
                value={strobeBrightness}
                onChange={(e) => setStrobeBrightness(Number(e.target.value))}
                className="w-full accent-cyan-400"
              />
              <div className="text-[10px] text-slate-500">
                Power draw: {(strobeBrightness * 0.12).toFixed(1)} W @ 12V bus
              </div>
            </div>
          </div>

          <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-1.5">
              SENSOR METADATA
            </h3>

            <div className="space-y-1.5 text-[11px]">
              <div className="flex justify-between">
                <span className="text-slate-400">Exposure Mode:</span>
                <span className="text-white">Auto (Underwater Profile)</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Shutter:</span>
                <span className="text-white">1/120s</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">ISO:</span>
                <span className="text-white">800</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Turbidity Estimate:</span>
                <span className="text-amber-400">12.4 NTU (Moderate)</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Max Optical Range:</span>
                <span className="text-white">~4.5 m (Clean Water)</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

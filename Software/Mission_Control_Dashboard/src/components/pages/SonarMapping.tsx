import React, { useState, useEffect, useRef } from 'react';
import {
  Scan,
  Compass,
  Sliders,
  Maximize2,
  RefreshCw,
  Eye,
  CheckCircle2,
  Volume2,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const SonarMapping: React.FC = () => {
  const { navigation, threats } = useTelemetry();

  const [frequency, setFrequency] = useState<'450kHz' | '900kHz'>('900kHz');
  const [rangeScale, setRangeScale] = useState<number>(30); // metres
  const [gain, setGain] = useState<number>(68); // %
  const [tvg, setTvg] = useState<number>(45); // %
  const [colormap, setColormap] = useState<'GREEN_PHOSPHOR' | 'COPPER' | 'AMBER'>('GREEN_PHOSPHOR');

  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  // Sweep animation
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let frameId: number;
    let angleDeg = -60; // sweep from -60 deg to +60 deg
    let direction = 1;

    const render = () => {
      angleDeg += direction * 0.8;
      if (angleDeg > 60) {
        angleDeg = 60;
        direction = -1;
      } else if (angleDeg < -60) {
        angleDeg = -60;
        direction = 1;
      }

      const width = canvas.width;
      const height = canvas.height;
      const originX = width / 2;
      const originY = height - 20;
      const maxRadius = height - 40;

      // Dark background with faint persistence
      ctx.fillStyle = 'rgba(4, 8, 18, 0.12)';
      ctx.fillRect(0, 0, width, height);

      // Draw sector grid outline (120 degree sector)
      ctx.strokeStyle = '#12233c';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(originX, originY, maxRadius, (-150 * Math.PI) / 180, (-30 * Math.PI) / 180);
      ctx.stroke();

      // Range arc rings
      [0.25, 0.5, 0.75, 1.0].forEach((frac) => {
        const r = maxRadius * frac;
        ctx.strokeStyle = '#102742';
        ctx.beginPath();
        ctx.arc(originX, originY, r, (-150 * Math.PI) / 180, (-30 * Math.PI) / 180);
        ctx.stroke();

        ctx.fillStyle = '#38bdf8';
        ctx.font = '9px monospace';
        ctx.fillText(`${(rangeScale * frac).toFixed(0)}m`, originX + 6, originY - r + 10);
      });

      // Bearing radial lines
      [-60, -40, -20, 0, 20, 40, 60].forEach((b) => {
        const rad = ((-90 + b) * Math.PI) / 180;
        ctx.strokeStyle = b === 0 ? '#0284c7' : '#0e2642';
        ctx.beginPath();
        ctx.moveTo(originX, originY);
        ctx.lineTo(originX + Math.cos(rad) * maxRadius, originY + Math.sin(rad) * maxRadius);
        ctx.stroke();

        ctx.fillStyle = '#64748b';
        ctx.font = '9px monospace';
        ctx.fillText(
          `${b > 0 ? '+' : ''}${b}°`,
          originX + Math.cos(rad) * (maxRadius + 14) - 8,
          originY + Math.sin(rad) * (maxRadius + 14) + 4
        );
      });

      // Synthetic seabed clutter & acoustic returns
      const primaryColor = colormap === 'GREEN_PHOSPHOR' ? '#10b981' : colormap === 'COPPER' ? '#f59e0b' : '#fb923c';

      // Seabed echo band
      ctx.fillStyle = colormap === 'GREEN_PHOSPHOR' ? 'rgba(16, 185, 129, 0.15)' : 'rgba(245, 158, 11, 0.15)';
      ctx.beginPath();
      ctx.ellipse(originX, originY - maxRadius * 0.85, maxRadius * 0.45, 18, 0, 0, Math.PI * 2);
      ctx.fill();

      // Diver Acoustic Contact: DET-NO-005 at bearing -20.2 deg, range 26.8m
      const targetBearing = -20.2;
      const targetRange = 26.8;
      const targetRad = ((-90 + targetBearing) * Math.PI) / 180;
      const targetDistPx = (targetRange / rangeScale) * maxRadius;
      const tx = originX + Math.cos(targetRad) * targetDistPx;
      const ty = originY + Math.sin(targetRad) * targetDistPx;

      // Draw acoustic echo blob
      ctx.fillStyle = primaryColor;
      ctx.shadowColor = primaryColor;
      ctx.shadowBlur = 12;
      ctx.beginPath();
      ctx.arc(tx, ty, 6, 0, Math.PI * 2);
      ctx.fill();
      ctx.shadowBlur = 0;

      // Acoustic shadow behind target
      ctx.fillStyle = 'rgba(0, 0, 0, 0.7)';
      ctx.beginPath();
      ctx.arc(tx, ty - 8, 8, 0, Math.PI * 2);
      ctx.fill();

      // Target Label
      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 9px monospace';
      ctx.fillText('DET-005 (Diver)', tx + 10, ty);
      ctx.fillStyle = '#67e8f9';
      ctx.fillText(`R: ${targetRange.toFixed(1)}m B: ${targetBearing}°`, tx + 10, ty + 10);

      // Sweeping Acoustic Beam Line
      const sweepRad = ((-90 + angleDeg) * Math.PI) / 180;
      ctx.strokeStyle = primaryColor;
      ctx.lineWidth = 2;
      ctx.shadowColor = primaryColor;
      ctx.shadowBlur = 8;
      ctx.beginPath();
      ctx.moveTo(originX, originY);
      ctx.lineTo(originX + Math.cos(sweepRad) * maxRadius, originY + Math.sin(sweepRad) * maxRadius);
      ctx.stroke();
      ctx.shadowBlur = 0;

      frameId = requestAnimationFrame(render);
    };

    render();
    return () => cancelAnimationFrame(frameId);
  }, [frequency, rangeScale, gain, tvg, colormap]);

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Scan className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              08 · FORWARD-LOOKING ACOUSTIC SONAR (FLS) & MAPPING
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950/80 border border-emerald-500/80 text-emerald-300">
              SIM OK · ACTIVE SECTOR SCAN
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            BluePrint Subsea Oculus M750d / Tritech Micron Multibeam · 120° Sector Polar Beamforming
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <div className="flex bg-naval-950 border border-naval-750 rounded p-0.5 text-xs font-mono">
            <button
              onClick={() => setFrequency('450kHz')}
              className={`px-2 py-1 rounded transition-colors text-[10px] font-bold ${
                frequency === '450kHz' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              450 kHz (Wide Search)
            </button>
            <button
              onClick={() => setFrequency('900kHz')}
              className={`px-2 py-1 rounded transition-colors text-[10px] font-bold ${
                frequency === '900kHz' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              900 kHz (Hi-Res Detail)
            </button>
          </div>
        </div>
      </div>

      {/* Main Grid: Sector Polar Canvas (Left 75%) + Sonar Controls (Right 25%) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Polar Canvas Screen */}
        <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md flex flex-col">
          <div className="flex items-center justify-between text-xs font-mono">
            <span className="font-bold text-slate-200">
              120° ACOUSTIC SECTOR DISPLAY
            </span>
            <div className="flex items-center space-x-2 text-[10px] text-slate-400">
              <span>COLORMAP:</span>
              <button
                onClick={() => setColormap('GREEN_PHOSPHOR')}
                className={`px-1.5 py-0.5 rounded ${colormap === 'GREEN_PHOSPHOR' ? 'bg-emerald-900 text-emerald-300 font-bold' : 'bg-naval-950'}`}
              >
                Green
              </button>
              <button
                onClick={() => setColormap('COPPER')}
                className={`px-1.5 py-0.5 rounded ${colormap === 'COPPER' ? 'bg-amber-900 text-amber-300 font-bold' : 'bg-naval-950'}`}
              >
                Copper
              </button>
              <button
                onClick={() => setColormap('AMBER')}
                className={`px-1.5 py-0.5 rounded ${colormap === 'AMBER' ? 'bg-orange-900 text-orange-300 font-bold' : 'bg-naval-950'}`}
              >
                Amber
              </button>
            </div>
          </div>

          <div className="relative w-full h-[460px] bg-black rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            <canvas
              ref={canvasRef}
              width={760}
              height={460}
              className="w-full h-full object-contain"
            />

            {/* Top Left Sonar Metrics */}
            <div className="absolute top-3 left-3 bg-naval-950/80 border border-naval-750 px-2.5 py-1.5 rounded font-mono text-[10px] space-y-0.5">
              <div className="text-cyan-tactical font-bold">RANGE: {rangeScale}m · PING: 15 Hz</div>
              <div className="text-slate-400">SPEED OF SOUND: 1500 m/s (Seawater Calibrated)</div>
              <div className="text-emerald-400">GAIN: {gain}% · TVG: {tvg}%</div>
            </div>
          </div>
        </div>

        {/* Right Sonar Tuning Controls */}
        <div className="lg:col-span-4 space-y-4">
          <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-1.5">
              ACOUSTIC PARAMETERS
            </h3>

            <div className="space-y-3 text-[11px]">
              <div>
                <div className="flex justify-between text-slate-400">
                  <span>Range Scale:</span>
                  <span className="text-cyan-tactical font-bold">{rangeScale} metres</span>
                </div>
                <div className="grid grid-cols-4 gap-1 mt-1">
                  {[15, 30, 60, 100].map((r) => (
                    <button
                      key={r}
                      onClick={() => setRangeScale(r)}
                      className={`py-1 rounded text-[10px] border font-mono ${
                        rangeScale === r
                          ? 'bg-cyan-600 text-white border-cyan-400'
                          : 'bg-naval-950 border-naval-750 text-slate-400 hover:text-white'
                      }`}
                    >
                      {r}m
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <div className="flex justify-between text-slate-400">
                  <span>Acoustic Receiver Gain:</span>
                  <span className="text-emerald-400 font-bold">{gain}%</span>
                </div>
                <input
                  type="range"
                  min="20"
                  max="100"
                  value={gain}
                  onChange={(e) => setGain(Number(e.target.value))}
                  className="w-full accent-emerald-400 mt-1"
                />
              </div>

              <div>
                <div className="flex justify-between text-slate-400">
                  <span>Time-Varied Gain (TVG):</span>
                  <span className="text-purple-300 font-bold">{tvg}% (20 log R)</span>
                </div>
                <input
                  type="range"
                  min="0"
                  max="100"
                  value={tvg}
                  onChange={(e) => setTvg(Number(e.target.value))}
                  className="w-full accent-purple-400 mt-1"
                />
              </div>

              <div className="pt-2 border-t border-naval-750 space-y-1 text-slate-400 text-[10px]">
                <div className="flex justify-between">
                  <span>Aperture:</span>
                  <span className="text-slate-200">120° Horizontal × 20° Vertical</span>
                </div>
                <div className="flex justify-between">
                  <span>Angular Resolution:</span>
                  <span className="text-slate-200">0.6° (Beamformed)</span>
                </div>
                <div className="flex justify-between">
                  <span>Target Classification:</span>
                  <span className="text-red-400 font-bold">1 ACTIVE CONTACT</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

import React, { useState, useEffect, useRef } from 'react';
import {
  Navigation,
  Compass,
  Crosshair,
  MapPin,
  Route,
  Activity,
  Layers,
  Sliders,
  CheckCircle2,
  AlertTriangle,
  ZoomIn,
  ZoomOut,
  Maximize2,
  Anchor,
  Eye,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { Waypoint } from '../../types/mission';
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';

export const NavigationLiveMap: React.FC = () => {
  const {
    navigation,
    missionPlan,
    telemetryHistory,
    operatingMode,
  } = useTelemetry();

  const [coordFormat, setCoordFormat] = useState<'LOCAL_ODOM' | 'WGS84_DD' | 'WGS84_DMS'>('LOCAL_ODOM');
  const [showRangeRings, setShowRangeRings] = useState(true);
  const [showContours, setShowContours] = useState(true);
  const [showUncertainty, setShowUncertainty] = useState(true);
  const [selectedWp, setSelectedWp] = useState<Waypoint | null>(missionPlan.waypoints[11] || null);

  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  // Re-draw 2D tactical lawnmower navigation canvas
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;

    // Clear background
    ctx.fillStyle = '#060a17';
    ctx.fillRect(0, 0, width, height);

    // Draw tactical grid
    ctx.strokeStyle = '#121d34';
    ctx.lineWidth = 1;
    const step = 40;
    for (let x = 0; x < width; x += step) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, height);
      ctx.stroke();
    }
    for (let y = 0; y < height; y += step) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(width, y);
      ctx.stroke();
    }

    // Origin and scale
    const cx = width / 2;
    const cy = height / 2;
    const scale = 0.55;

    // Bathymetry contours if enabled
    if (showContours) {
      ctx.strokeStyle = 'rgba(0, 240, 255, 0.08)';
      ctx.lineWidth = 1.5;
      [80, 140, 200, 260].forEach((r, idx) => {
        ctx.beginPath();
        ctx.ellipse(cx, cy, r * 1.4, r * 0.9, 0.1, 0, Math.PI * 2);
        ctx.stroke();
        ctx.fillStyle = 'rgba(0, 240, 255, 0.25)';
        ctx.font = '9px monospace';
        ctx.fillText(`-${10 + idx * 5}m contour`, cx + r * 1.1, cy - 10);
      });
    }

    // Lawnmower Basin Perimeter (Matching Screenshot 2)
    ctx.strokeStyle = 'rgba(239, 68, 68, 0.4)';
    ctx.lineWidth = 1.5;
    ctx.setLineDash([4, 4]);
    ctx.strokeRect(cx - 240, cy - 160, 480, 320);
    ctx.setLineDash([]);

    // Lawnmower planned waypoints
    const wps = [
      { x: -200, y: -120 }, { x: 200, y: -120 },
      { x: 200, y: -80 },  { x: -200, y: -80 },
      { x: -200, y: -40 },  { x: 200, y: -40 },
      { x: 200, y: 0 },    { x: -200, y: 0 },
      { x: -200, y: 40 },   { x: 200, y: 40 },
      { x: 200, y: 80 },   { x: -200, y: 80 },
      { x: -200, y: 120 },  { x: 200, y: 120 },
    ];

    // Planned path (dotted line)
    ctx.strokeStyle = 'rgba(100, 116, 139, 0.5)';
    ctx.lineWidth = 1;
    ctx.setLineDash([3, 5]);
    ctx.beginPath();
    wps.forEach((pt, i) => {
      const px = cx + pt.x * scale * 1.8;
      const py = cy + pt.y * scale * 1.8;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    });
    ctx.stroke();
    ctx.setLineDash([]);

    // Planned Waypoint markers
    wps.forEach((pt, i) => {
      const px = cx + pt.x * scale * 1.8;
      const py = cy + pt.y * scale * 1.8;
      ctx.strokeStyle = i < 11 ? '#10b981' : '#64748b';
      ctx.fillStyle = i < 11 ? 'rgba(16, 185, 129, 0.2)' : 'rgba(100, 116, 139, 0.2)';
      ctx.beginPath();
      ctx.arc(px, py, 3.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    });

    // Actual Dead-Reckoned Track (Cyan solid line with glow)
    const track = [
      { x: -200, y: -120 }, { x: 195, y: -122 },
      { x: 202, y: -79 },   { x: -198, y: -81 },
      { x: -201, y: -38 },  { x: 204, y: -41 },
      { x: 198, y: 2 },     { x: -195, y: -1 },
      { x: -199, y: 39 },   { x: 201, y: 42 },
      { x: 199, y: 78 },    { x: -60, y: 80 }, // current sub pos
    ];

    ctx.strokeStyle = '#00f0ff';
    ctx.lineWidth = 2;
    ctx.shadowColor = '#00f0ff';
    ctx.shadowBlur = 8;
    ctx.beginPath();
    track.forEach((pt, i) => {
      const px = cx + pt.x * scale * 1.8;
      const py = cy + pt.y * scale * 1.8;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    });
    ctx.stroke();
    ctx.shadowBlur = 0;

    // Contact detections marked on canvas (Matching Screenshot 2 pink crosses)
    const contacts = [
      { x: -150, y: -60, label: 'DET-001' },
      { x: -70, y: 15, label: 'DET-005 (Diver)' },
    ];
    contacts.forEach((c) => {
      const cx_pt = cx + c.x * scale * 1.8;
      const cy_pt = cy + c.y * scale * 1.8;
      ctx.strokeStyle = '#f43f5e';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(cx_pt - 5, cy_pt - 5);
      ctx.lineTo(cx_pt + 5, cy_pt + 5);
      ctx.moveTo(cx_pt + 5, cy_pt - 5);
      ctx.lineTo(cx_pt - 5, cy_pt + 5);
      ctx.stroke();
    });

    // Submarine Current Position (Current heading pointer)
    const subX = cx - 60 * scale * 1.8;
    const subY = cy + 80 * scale * 1.8;

    // EKF 1-sigma uncertainty ellipse (Orange dashed)
    if (showUncertainty) {
      ctx.strokeStyle = '#f59e0b';
      ctx.lineWidth = 1.2;
      ctx.setLineDash([4, 3]);
      ctx.fillStyle = 'rgba(245, 158, 11, 0.1)';
      ctx.beginPath();
      ctx.ellipse(subX, subY, 26, 16, 0.3, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#f59e0b';
      ctx.font = '9px monospace';
      ctx.fillText('EKF 1σ (±9.4m)', subX + 28, subY + 4);
    }

    // Range rings around sub if enabled
    if (showRangeRings) {
      ctx.strokeStyle = 'rgba(0, 240, 255, 0.15)';
      ctx.lineWidth = 1;
      [35, 70, 105].forEach((rad, idx) => {
        ctx.beginPath();
        ctx.arc(subX, subY, rad, 0, Math.PI * 2);
        ctx.stroke();
        ctx.fillStyle = 'rgba(0, 240, 255, 0.3)';
        ctx.font = '8px monospace';
        ctx.fillText(`${(idx + 1) * 15}m`, subX + rad - 12, subY - 2);
      });
    }

    // Submarine Icon (Chevron heading arrow)
    ctx.save();
    ctx.translate(subX, subY);
    ctx.rotate((navigation.heading * Math.PI) / 180);
    ctx.fillStyle = '#ffffff';
    ctx.strokeStyle = '#00f0ff';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, -12);
    ctx.lineTo(8, 10);
    ctx.lineTo(0, 5);
    ctx.lineTo(-8, 10);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    ctx.restore();

    // Recovery dock point
    ctx.strokeStyle = '#10b981';
    ctx.lineWidth = 2;
    ctx.strokeRect(cx - 200 * scale * 1.8 - 6, cy - 120 * scale * 1.8 - 6, 12, 12);
    ctx.fillStyle = '#10b981';
    ctx.font = '10px monospace';
    ctx.fillText('DOCK (ORIGIN)', cx - 200 * scale * 1.8 + 12, cy - 120 * scale * 1.8 + 4);
  }, [navigation, showRangeRings, showContours, showUncertainty]);

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Page Title & Navigation Status */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Navigation className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              02 · NAVIGATION & LIVE TACTICAL MAP
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950/80 border border-purple-500/80 text-purple-300">
              EKF DEAD RECKONING
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            VectorNav VN-100 AHRS + Water Linked DVL-A50 Fusion (Handbook §5.2) · Local Odometry Frame (REP-105 standard)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <div className="flex bg-naval-950 border border-naval-700 rounded p-0.5 text-xs font-mono">
            <button
              onClick={() => setCoordFormat('LOCAL_ODOM')}
              className={`px-2 py-1 rounded transition-colors ${
                coordFormat === 'LOCAL_ODOM' ? 'bg-cyan-600 text-white font-bold' : 'text-slate-400 hover:text-white'
              }`}
            >
              LOCAL (X/Y)
            </button>
            <button
              onClick={() => setCoordFormat('WGS84_DD')}
              className={`px-2 py-1 rounded transition-colors ${
                coordFormat === 'WGS84_DD' ? 'bg-cyan-600 text-white font-bold' : 'text-slate-400 hover:text-white'
              }`}
            >
              LAT/LON (DD)
            </button>
          </div>
        </div>
      </div>

      {/* Main Grid: Tactical Canvas (Left 70%) + Nav Parameters & WP Table (Right 30%) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Tactical Canvas Section */}
        <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 shadow-md flex flex-col">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <span className="text-xs font-mono font-bold tracking-widest text-slate-200">
                TACTICAL SITUATION DISPLAY
              </span>
              <span className="text-[10px] font-mono text-cyan-400 bg-cyan-950/60 border border-cyan-800 px-2 py-0.5 rounded">
                SIMULATED BASIN: 250m × 180m
              </span>
            </div>

            <div className="flex items-center space-x-2 text-xs font-mono">
              <label className="flex items-center space-x-1 text-[11px] text-slate-300 cursor-pointer">
                <input
                  type="checkbox"
                  checked={showRangeRings}
                  onChange={(e) => setShowRangeRings(e.target.checked)}
                  className="rounded bg-naval-950 border-naval-700 text-cyan-500 text-xs"
                />
                <span>Rings</span>
              </label>
              <label className="flex items-center space-x-1 text-[11px] text-slate-300 cursor-pointer">
                <input
                  type="checkbox"
                  checked={showContours}
                  onChange={(e) => setShowContours(e.target.checked)}
                  className="rounded bg-naval-950 border-naval-700 text-cyan-500 text-xs"
                />
                <span>Contours</span>
              </label>
              <label className="flex items-center space-x-1 text-[11px] text-slate-300 cursor-pointer">
                <input
                  type="checkbox"
                  checked={showUncertainty}
                  onChange={(e) => setShowUncertainty(e.target.checked)}
                  className="rounded bg-naval-950 border-naval-700 text-cyan-500 text-xs"
                />
                <span>1σ Uncertainty</span>
              </label>
            </div>
          </div>

          {/* Canvas container */}
          <div className="relative w-full h-[480px] bg-naval-950 rounded border border-naval-800 overflow-hidden flex items-center justify-center">
            <canvas
              ref={canvasRef}
              width={820}
              height={480}
              className="w-full h-full object-contain"
            />

            {/* Canvas HUD overlays */}
            <div className="absolute top-3 left-3 bg-naval-950/80 border border-naval-750 px-2.5 py-1.5 rounded font-mono text-[11px] space-y-0.5">
              <div className="text-cyan-tactical font-bold">POS: 542.1 E, 223.5 N m</div>
              <div className="text-slate-400">DEPTH: {navigation.depth.toFixed(1)} m · SPEED: {navigation.speed.toFixed(2)} m/s</div>
              <div className="text-amber-400">UNCERTAINTY: ±{navigation.uncertainty1Sigma.toFixed(1)} m (DEGRADING)</div>
            </div>

            <div className="absolute bottom-3 left-3 bg-naval-950/80 border border-naval-750 px-2.5 py-1.5 rounded font-mono text-[10px] text-slate-400">
              Local odometry frame (metres from launch origin). Simulated basin — no geographic reference configured.
            </div>

            <div className="absolute bottom-3 right-3 flex space-x-1 font-mono text-xs">
              <button
                onClick={() => {}}
                className="p-1.5 bg-naval-900 hover:bg-naval-800 border border-naval-700 text-slate-300 rounded"
                title="Zoom In"
              >
                <ZoomIn className="w-4 h-4" />
              </button>
              <button
                onClick={() => {}}
                className="p-1.5 bg-naval-900 hover:bg-naval-800 border border-naval-700 text-slate-300 rounded"
                title="Zoom Out"
              >
                <ZoomOut className="w-4 h-4" />
              </button>
              <button
                onClick={() => {}}
                className="p-1.5 bg-naval-900 hover:bg-naval-800 border border-naval-700 text-slate-300 rounded"
                title="Center on Vehicle"
              >
                <Crosshair className="w-4 h-4 text-cyan-tactical" />
              </button>
            </div>
          </div>

          {/* Depth Profile vs Bathymetry Chart */}
          <div className="bg-naval-950/60 border border-naval-800 rounded p-2.5 space-y-1">
            <div className="flex justify-between items-center text-[10px] font-mono text-slate-400">
              <span className="font-bold text-slate-300">DEPTH TRANSECT & SEABED CLEARANCE (m)</span>
              <span>Altitude: 4.5 m above seabed</span>
            </div>
            <div className="h-24 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={telemetryHistory}>
                  <XAxis dataKey="time" hide />
                  <YAxis domain={[0, 25]} reversed stroke="#475569" fontSize={9} tickLine={false} />
                  <Tooltip
                    contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e293b', fontSize: '10px' }}
                    labelFormatter={() => 'Depth Profile'}
                  />
                  <Area type="monotone" dataKey="depth" stroke="#00f0ff" fill="#00f0ff" fillOpacity={0.15} />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        {/* Right 30%: Navigation Telemetry & Waypoints Breakdown */}
        <div className="lg:col-span-4 space-y-4">
          {/* Kinematics Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-1.5 flex items-center justify-between">
              <span>NAV KINEMATICS & AHRS</span>
              <span className="text-[10px] text-emerald-400 font-normal">VN-100 LOCKED</span>
            </h3>

            <div className="grid grid-cols-2 gap-2 text-[11px]">
              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">TRUE HEADING</div>
                <div className="text-base font-bold text-cyan-tactical">{navigation.heading.toFixed(1)}°</div>
                <div className="text-[9px] text-slate-500">Magnetic var: -1.2°</div>
              </div>
              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">DVL SPEED</div>
                <div className="text-base font-bold text-emerald-400">{navigation.speed.toFixed(2)} m/s</div>
                <div className="text-[9px] text-slate-500">Bottom lock OK</div>
              </div>
              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">PITCH / ROLL</div>
                <div className="text-sm font-bold text-white">{navigation.pitch.toFixed(1)}° / {navigation.roll.toFixed(1)}°</div>
                <div className="text-[9px] text-slate-500">Trim angle: nominal</div>
              </div>
              <div className="bg-naval-950 p-2 rounded border border-naval-800">
                <div className="text-slate-400 text-[10px]">TARGET DEPTH</div>
                <div className="text-sm font-bold text-purple-300">14.0 m</div>
                <div className="text-[9px] text-slate-500">Hold error: ±0.15m</div>
              </div>
            </div>
          </div>

          {/* Active Waypoints Track */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-3.5 space-y-3 font-mono text-xs shadow-md">
            <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
              <span className="font-bold text-xs text-white">MISSION WAYPOINTS (AUSS-SIM-001)</span>
              <span className="text-[10px] text-slate-400">12 of 16 Complete</span>
            </div>

            <div className="space-y-1.5 max-h-[300px] overflow-y-auto pr-1">
              {missionPlan.waypoints.map((wp, idx) => {
                const isCurrent = idx === 11;
                const isPassed = idx < 11;
                return (
                  <div
                    key={wp.id}
                    onClick={() => setSelectedWp(wp)}
                    className={`p-2 rounded border cursor-pointer transition-colors text-[11px] flex items-center justify-between ${
                      isCurrent
                        ? 'bg-cyan-950/60 border-cyan-500/80 text-white shadow-tactical-cyan'
                        : isPassed
                        ? 'bg-naval-950/40 border-naval-800 text-slate-400'
                        : 'bg-naval-950 border-naval-750 text-slate-300 hover:border-slate-500'
                    }`}
                  >
                    <div className="flex items-center space-x-2">
                      <span className={`w-2 h-2 rounded-full ${
                        isCurrent ? 'bg-cyan-400 animate-pulse' : isPassed ? 'bg-emerald-500' : 'bg-slate-600'
                      }`} />
                      <span className="font-bold">WP{idx + 1}</span>
                      <span className="text-[10px] text-slate-400">({(wp.x ?? 0).toFixed(0)}m, {(wp.y ?? 0).toFixed(0)}m)</span>
                    </div>

                    <div className="flex items-center space-x-2">
                      <span className="text-[10px] text-cyan-tactical">{wp.depth ?? wp.targetDepthM ?? 14}m</span>
                      <span className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                        isCurrent ? 'bg-cyan-500 text-black' : isPassed ? 'text-emerald-400' : 'text-slate-500'
                      }`}>
                        {isCurrent ? 'ACTIVE' : isPassed ? 'PASS' : 'NEXT'}
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

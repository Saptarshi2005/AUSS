import React, { useState } from 'react';
import {
  Compass,
  Layers,
  Navigation,
  Crosshair,
  MapPin,
  Route,
  Activity,
  CheckCircle2,
  AlertCircle,
  Eye,
  Sliders,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { TacticalMap } from '../common/TacticalMap';
import { Waypoint } from '../../types/mission';
import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';

export const MapNavigation: React.FC = () => {
  const {
    navigation,
    missionPlan,
    telemetryHistory,
  } = useTelemetry();

  const [selectedWaypoint, setSelectedWaypoint] = useState<Waypoint | null>(missionPlan.waypoints[3] || null);
  const [showEkfMatrixModal, setShowEkfMatrixModal] = useState(false);

  // Depth profile data
  const depthProfileData = telemetryHistory.map((pt) => ({
    time: pt.time,
    depth: pt.depth,
    seabedAltitude: pt.depth + 18.5, // Total bathymetric depth
  }));

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Navigation Overview Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Navigation className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              TACTICAL MAP & GEOSPATIAL NAVIGATION WORKSPACE
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Coordinate System: WGS 84 / REP-105 standard | Primary Reference: Handbook Chapter 5 (EKF Sensor Fusion)
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => setShowEkfMatrixModal(true)}
            className="px-3 py-1.5 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/40 text-xs font-mono font-semibold flex items-center space-x-1.5 transition-colors"
          >
            <Sliders className="w-3.5 h-3.5" />
            <span>INSPECT EKF COVARIANCE (15-STATE)</span>
          </button>
        </div>
      </div>

      {/* Main Grid: Left Map Workspace (8 cols) + Right Telemetry & Waypoints (4 cols) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Left Column: Full-Height Interactive Map + Subsea Depth Profile */}
        <div className="lg:col-span-8 space-y-4">
          {/* Tactical Map Container */}
          <div className="h-[460px] w-full rounded-lg overflow-hidden border border-naval-700/80 shadow-tactical-cyan relative">
            <TacticalMap
              height="100%"
              interactive={true}
              onSelectWaypoint={(wp) => setSelectedWaypoint(wp)}
              showAllControls={true}
            />
          </div>

          {/* Depth Profile Chart (Planned vs Actual Dive Trajectory) */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center space-x-2">
                <Layers className="w-4 h-4 text-cyan-tactical" />
                <h3 className="font-mono font-bold text-xs tracking-wider text-white">SUBSEA DIVE BATHYMETRY & DEPTH PROFILE</h3>
              </div>
              <div className="flex items-center space-x-3 text-[10px] font-mono text-slate-400">
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-1 bg-cyan-400" />
                  <span>Submarine Depth: {navigation.depthM.toFixed(1)} m</span>
                </span>
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-1 bg-slate-600" />
                  <span>Seabed Floor (DVL Altitude: {navigation.dvlAltitudeM.toFixed(1)} m)</span>
                </span>
              </div>
            </div>

            <div className="h-40 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={depthProfileData}>
                  <XAxis dataKey="time" stroke="#475569" fontSize={10} tickLine={false} />
                  <YAxis
                    reversed
                    stroke="#00f0ff"
                    fontSize={10}
                    tickLine={false}
                    domain={[0, 70]}
                    label={{ value: 'Depth (m)', angle: -90, position: 'insideLeft', fill: '#64748b', fontSize: 10 }}
                  />
                  <Tooltip
                    contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e3056', fontSize: '11px', fontFamily: 'monospace' }}
                  />
                  <Area type="monotone" dataKey="depth" stroke="#00f0ff" fill="rgba(0, 240, 255, 0.2)" strokeWidth={2} name="Vehicle Depth (m)" />
                  <Area type="monotone" dataKey="seabedAltitude" stroke="#334155" fill="rgba(15, 23, 42, 0.7)" strokeWidth={1.5} name="Seabed Floor (m)" />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        {/* Right Column: Attitude Indicators, Sensor Fusion Status, Waypoint Inspector */}
        <div className="lg:col-span-4 space-y-4">
          {/* Attitude & Heading Artificial Horizon Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <h3 className="font-mono font-bold text-xs tracking-wider text-white mb-3 flex items-center space-x-2">
              <Compass className="w-4 h-4 text-cyan-tactical" />
              <span>VEHICLE ATTITUDE & ARTIFICIAL HORIZON</span>
            </h3>

            <div className="grid grid-cols-2 gap-3 items-center">
              {/* Compass Rose */}
              <div className="flex flex-col items-center">
                <div className="relative w-28 h-28 rounded-full border-2 border-naval-700 bg-naval-950 flex items-center justify-center shadow-inner">
                  {/* Cardinal points */}
                  <span className="absolute top-1 text-[9px] font-mono text-cyan-400 font-bold">N</span>
                  <span className="absolute bottom-1 text-[9px] font-mono text-slate-500 font-bold">S</span>
                  <span className="absolute right-1.5 text-[9px] font-mono text-slate-500 font-bold">E</span>
                  <span className="absolute left-1.5 text-[9px] font-mono text-slate-500 font-bold">W</span>

                  {/* Compass needle */}
                  <div
                    className="w-1 h-20 transition-transform duration-300 relative flex flex-col items-center justify-between"
                    style={{ transform: `rotate(${navigation.headingDeg}deg)` }}
                  >
                    <div className="w-0 h-0 border-l-[4px] border-l-transparent border-r-[4px] border-r-transparent border-b-[24px] border-b-cyan-tactical" />
                    <div className="w-0 h-0 border-l-[4px] border-l-transparent border-r-[4px] border-r-transparent border-t-[24px] border-t-red-500" />
                  </div>
                </div>
                <div className="font-mono font-bold text-white text-xs mt-1.5">
                  HEADING: {navigation.headingDeg.toFixed(0)}°
                </div>
              </div>

              {/* Pitch & Roll Indicators */}
              <div className="space-y-2.5 font-mono text-xs">
                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">PITCH (TRIM ANGLE)</div>
                  <div className="font-bold text-cyan-300 text-sm mt-0.5">
                    {navigation.pitchDeg > 0 ? `+${navigation.pitchDeg}°` : `${navigation.pitchDeg}°`}
                  </div>
                  <div className="text-[9px] text-slate-500">Trim: -1.4° Bow-down cruise</div>
                </div>

                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">ROLL (METACENTRIC)</div>
                  <div className="font-bold text-emerald-400 text-sm mt-0.5">
                    {navigation.rollDeg > 0 ? `+${navigation.rollDeg}°` : `${navigation.rollDeg}°`}
                  </div>
                  <div className="text-[9px] text-slate-500">BG Stability: High</div>
                </div>

                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">DVL BOTTOM LOCK</div>
                  <div className="font-bold text-emerald-400 text-xs mt-0.5">
                    {navigation.dvlBottomTrackLock ? '4/4 BEAMS VALID' : 'UNLOCKED'}
                  </div>
                  <div className="text-[9px] text-slate-400">Altitude: {navigation.dvlAltitudeM.toFixed(1)} m</div>
                </div>
              </div>
            </div>
          </div>

          {/* Waypoints List & Telemetry Inspector Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2 pb-1.5 border-b border-naval-750">
              <div className="flex items-center space-x-2">
                <Route className="w-4 h-4 text-cyan-tactical" />
                <h3 className="font-mono font-bold text-xs tracking-wider text-white">MISSION WAYPOINT LIST</h3>
              </div>
              <span className="text-[10px] font-mono text-slate-400">
                {missionPlan.waypoints.filter(w => w.status === 'REACHED').length}/{missionPlan.waypoints.length} Reached
              </span>
            </div>

            <div className="max-h-48 overflow-y-auto space-y-1.5 pr-1">
              {missionPlan.waypoints.map((wp) => {
                const isSelected = selectedWaypoint?.id === wp.id;
                const isReached = wp.status === 'REACHED';
                const isActive = wp.status === 'ACTIVE';

                return (
                  <button
                    key={wp.id}
                    onClick={() => setSelectedWaypoint(wp)}
                    className={`w-full text-left p-2 rounded text-xs font-mono transition-all flex items-center justify-between border ${
                      isSelected
                        ? 'bg-naval-750 border-cyan-400 text-cyan-200'
                        : 'bg-naval-850 border-naval-750 text-slate-300 hover:bg-naval-800'
                    }`}
                  >
                    <div className="flex items-center space-x-2">
                      <span
                        className={`w-5 h-5 rounded-full flex items-center justify-center text-[10px] font-bold ${
                          isActive
                            ? 'bg-cyan-tactical text-naval-950 shadow-tactical-cyan'
                            : isReached
                            ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40'
                            : 'bg-naval-700 text-slate-400'
                        }`}
                      >
                        {wp.order}
                      </span>
                      <div>
                        <div className="font-semibold text-white text-[11px] truncate max-w-[130px]">{wp.name}</div>
                        <div className="text-[10px] text-slate-400">
                          {wp.targetDepthM}m • {wp.targetSpeedMps}m/s
                        </div>
                      </div>
                    </div>

                    <div className="text-right">
                      <span
                        className={`px-1.5 py-0.2 rounded text-[9px] font-bold ${
                          isActive
                            ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 animate-pulse'
                            : isReached
                            ? 'text-emerald-400'
                            : 'text-slate-500'
                        }`}
                      >
                        {wp.status}
                      </span>
                    </div>
                  </button>
                );
              })}
            </div>

            {/* Selected Waypoint Detail Panel */}
            {selectedWaypoint && (
              <div className="mt-3 p-2.5 rounded bg-naval-950 border border-naval-700/80 text-xs font-mono space-y-1.5">
                <div className="flex items-center justify-between text-cyan-tactical font-bold text-[11px] border-b border-naval-750 pb-1">
                  <span>INSPECTING WP {selectedWaypoint.order}: {selectedWaypoint.name}</span>
                  <span className="text-slate-400 text-[10px]">Lat/Lon Fix</span>
                </div>
                <div className="grid grid-cols-2 gap-1 text-[11px] text-slate-300">
                  <div>Lat: <strong className="text-white">{selectedWaypoint.latitude.toFixed(4)}° N</strong></div>
                  <div>Lon: <strong className="text-white">{selectedWaypoint.longitude.toFixed(4)}° E</strong></div>
                  <div>Depth Setpoint: <strong className="text-cyan-300">{selectedWaypoint.targetDepthM} m</strong></div>
                  <div>Cruise Speed: <strong className="text-white">{selectedWaypoint.targetSpeedMps} m/s</strong></div>
                  <div>Loiter Hold: <strong className="text-white">{selectedWaypoint.loiterTimeSec}s</strong></div>
                  <div>Action: <strong className="text-amber-300">{selectedWaypoint.action}</strong></div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* EKF Matrix Modal (15-State Filter per Handbook §5.2) */}
      {showEkfMatrixModal && (
        <div className="fixed inset-0 z-50 bg-black/75 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-naval-900 border border-cyan-500/50 rounded-lg max-w-2xl w-full p-6 shadow-tactical-cyan space-y-4">
            <div className="flex items-center justify-between border-b border-naval-750 pb-2">
              <div className="flex items-center space-x-2">
                <Sliders className="w-5 h-5 text-cyan-tactical" />
                <h3 className="font-mono font-bold text-sm text-white">
                  ROS 2 robot_localization EKF Filter Diagnostics (Handbook §5.2)
                </h3>
              </div>
              <button
                onClick={() => setShowEkfMatrixModal(false)}
                className="text-slate-400 hover:text-white font-mono text-sm"
              >
                ✕
              </button>
            </div>

            <div className="text-xs text-slate-300 space-y-2 font-mono">
              <p className="leading-relaxed">
                The 15-state Extended Kalman Filter operates at <strong className="text-cyan-tactical">50.0 Hz</strong> fusing three core ROS 2 message inputs:
              </p>
              <div className="bg-naval-950 p-2.5 rounded border border-naval-750 space-y-1 text-[11px]">
                <div>• <span className="text-cyan-300">/auss/imu</span> (sensor_msgs/msg/Imu): Fuses Roll, Pitch, Yaw & Gyro angular rates.</div>
                <div>• <span className="text-cyan-300">/auss/dvl_odom</span> (nav_msgs/msg/Odometry): Fuses vx, vy, vz linear velocities directly from Water Linked DVL A50.</div>
                <div>• <span className="text-cyan-300">/auss/depth_odom</span> (nav_msgs/msg/Odometry): Bar30 pressure sensor fuses absolute Z depth.</div>
              </div>

              <div className="p-2.5 rounded bg-amber-950/30 border border-amber-500/40 text-[11px] text-amber-300">
                <strong>Engineering Rule (§5.2.1):</strong> Never fuse linear acceleration (ax, ay, az) from IMU accelerometer underwater. Thruster cavitation vibrations cause catastrophic double-integration divergence.
              </div>

              <div className="pt-2">
                <div className="text-[11px] text-slate-400 font-bold mb-1">State Vector [x, y, z, r, p, y, vx, vy, vz, vr, vp, vy, ax, ay, az]:</div>
                <div className="grid grid-cols-5 gap-1.5 text-[10px] text-center">
                  <div className="p-1 rounded bg-naval-800 border border-naval-700">x: DR Est</div>
                  <div className="p-1 rounded bg-naval-800 border border-naval-700">y: DR Est</div>
                  <div className="p-1 rounded bg-emerald-950/60 border border-emerald-500/40 text-emerald-300">z: -42.3m</div>
                  <div className="p-1 rounded bg-emerald-950/60 border border-emerald-500/40 text-emerald-300">roll: +0.6°</div>
                  <div className="p-1 rounded bg-emerald-950/60 border border-emerald-500/40 text-emerald-300">pitch: -1.4°</div>
                  <div className="p-1 rounded bg-emerald-950/60 border border-emerald-500/40 text-emerald-300">yaw: 273.0°</div>
                  <div className="p-1 rounded bg-cyan-950/60 border border-cyan-500/40 text-cyan-300">vx: 2.10 m/s</div>
                  <div className="p-1 rounded bg-cyan-950/60 border border-cyan-500/40 text-cyan-300">vy: 0.04 m/s</div>
                  <div className="p-1 rounded bg-cyan-950/60 border border-cyan-500/40 text-cyan-300">vz: -0.02 m/s</div>
                  <div className="p-1 rounded bg-slate-900 border border-slate-700 text-slate-500">accel: IGNORED</div>
                </div>
              </div>
            </div>

            <div className="flex justify-end pt-2 border-t border-naval-750">
              <button
                onClick={() => setShowEkfMatrixModal(false)}
                className="px-4 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-mono font-bold text-xs"
              >
                CLOSE DIAGNOSTICS
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

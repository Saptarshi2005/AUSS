import React, { useState } from 'react';
import {
  Compass,
  Layers,
  BatteryMedium,
  Radio,
  Thermometer,
  HardDrive,
  Activity,
  Gauge,
  Cpu,
  Clock,
  RefreshCw,
  Zap,
  Shield,
  Navigation,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from 'recharts';

export const LiveTelemetry: React.FC = () => {
  const {
    navigation,
    power,
    sensors,
    communication,
    telemetryHistory,
    operatingMode,
    failsafeState,
  } = useTelemetry();

  const [timeRange, setTimeRange] = useState<'1m' | '5m' | '15m' | '1h'>('15m');
  const [selectedCategory, setSelectedCategory] = useState<'ALL' | 'NAV' | 'POWER' | 'ENV' | 'COMMS'>('ALL');

  // Filter history based on time range
  const historySliceCount = timeRange === '1m' ? 10 : timeRange === '5m' ? 25 : timeRange === '15m' ? 50 : 90;
  const chartData = telemetryHistory.slice(-historySliceCount);

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header & Controls Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Activity className="w-5 h-5 text-cyan-tactical animate-pulse" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              REAL-TIME TELEMETRY SUBSCRIPTION STREAM
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Cadence: 100 Hz Teensy PID / 50 Hz ROS 2 EKF / Ingestion Rate: 1.0s / Protocol: micro-ROS UDP + WebSocket
          </p>
        </div>

        <div className="flex items-center space-x-2">
          {/* Category Filter */}
          <div className="flex bg-naval-950 rounded border border-naval-750 p-0.5 text-[11px] font-mono">
            {(['ALL', 'NAV', 'POWER', 'ENV', 'COMMS'] as const).map((cat) => (
              <button
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`px-2 py-1 rounded transition-colors ${
                  selectedCategory === cat ? 'bg-cyan-600 text-white font-bold' : 'text-slate-400 hover:text-white'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          {/* Time Range Selector */}
          <div className="flex bg-naval-950 rounded border border-naval-750 p-0.5 text-[11px] font-mono">
            {(['1m', '5m', '15m', '1h'] as const).map((r) => (
              <button
                key={r}
                onClick={() => setTimeRange(r)}
                className={`px-2 py-1 rounded transition-colors ${
                  timeRange === r ? 'bg-naval-750 text-cyan-tactical font-bold' : 'text-slate-400 hover:text-white'
                }`}
              >
                {r}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* 1. NAVIGATION TELEMETRY CATEGORY */}
      {(selectedCategory === 'ALL' || selectedCategory === 'NAV') && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3">
          <div className="flex items-center justify-between pb-1.5 border-b border-naval-750">
            <div className="flex items-center space-x-2">
              <Navigation className="w-4 h-4 text-cyan-tactical" />
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">1. NAVIGATION & ATTITUDE SENSING</h3>
            </div>
            <span className="text-[10px] font-mono text-emerald-400 bg-naval-950 px-2 py-0.5 rounded border border-naval-750">
              Source: {navigation.positionSource} (Covariance: ±{navigation.positionUncertaintyRadiusM.toFixed(1)}m)
            </span>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2 font-mono text-xs">
            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">LATITUDE / LONGITUDE</div>
              <div className="font-bold text-white text-xs mt-1">
                {navigation.latitude.toFixed(5)}° N
              </div>
              <div className="font-bold text-white text-xs">
                {navigation.longitude.toFixed(5)}° E
              </div>
              <div className="text-[9px] text-slate-400 mt-1">
                GNSS: {navigation.gnssAvailable ? 'FIX VALID' : 'DENIED (SUBMERGED)'}
              </div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">DEPTH & PRESSURE</div>
              <div className="font-bold text-cyan-tactical text-base mt-1">
                {navigation.depthM.toFixed(2)} m
              </div>
              <div className="text-[10px] text-slate-300">
                {sensors.pressureBar.toFixed(2)} bar
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Bar30 MS5837 I2C</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">HEADING & AHRS</div>
              <div className="font-bold text-white text-base mt-1">
                {navigation.headingDeg.toFixed(1)}°
              </div>
              <div className="text-[10px] text-slate-300">
                Pitch: {navigation.pitchDeg}° | Roll: {navigation.rollDeg}°
              </div>
              <div className="text-[9px] text-slate-400 mt-1">VectorNav VN-100 TTL</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">LINEAR VELOCITIES (XYZ)</div>
              <div className="font-bold text-white text-xs mt-1">
                u (Surge): {navigation.linearVelocity.u.toFixed(2)} m/s
              </div>
              <div className="text-[11px] text-slate-300">
                v (Sway): {navigation.linearVelocity.v.toFixed(2)} m/s
              </div>
              <div className="text-[11px] text-slate-300">
                w (Heave): {navigation.linearVelocity.w.toFixed(2)} m/s
              </div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">DVL BOTTOM TRACK</div>
              <div className="font-bold text-emerald-400 text-sm mt-1">
                {navigation.dvlBottomTrackLock ? 'LOCKED (4-BEAM)' : 'SEARCHING'}
              </div>
              <div className="text-[10px] text-slate-300">
                Altitude: {navigation.dvlAltitudeM.toFixed(1)} m
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Water Linked A50</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">ANGULAR RATE (PQR)</div>
              <div className="font-bold text-white text-[11px] mt-1">
                p: {navigation.angularVelocity.p.toFixed(3)} rad/s
              </div>
              <div className="text-[11px] text-slate-300">
                q: {navigation.angularVelocity.q.toFixed(3)} rad/s
              </div>
              <div className="text-[11px] text-slate-300">
                r: {navigation.angularVelocity.r.toFixed(3)} rad/s
              </div>
            </div>
          </div>
        </div>
      )}

      {/* 2. POWER & BMS CATEGORY */}
      {(selectedCategory === 'ALL' || selectedCategory === 'POWER') && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3">
          <div className="flex items-center justify-between pb-1.5 border-b border-naval-750">
            <div className="flex items-center space-x-2">
              <Zap className="w-4 h-4 text-emerald-400" />
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">2. POWER SYSTEM & BATTERY MANAGEMENT (4S10P)</h3>
            </div>
            <span className="text-[10px] font-mono text-cyan-300 bg-naval-950 px-2 py-0.5 rounded border border-naval-750">
              Bus Standard: {power.configuredVoltageStandard} | Daly 60A Smart BMS
            </span>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2 font-mono text-xs">
            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">STATE OF CHARGE</div>
              <div className={`font-bold text-base mt-1 ${power.socPct <= 20 ? 'text-red-400 animate-pulse' : 'text-emerald-400'}`}>
                {power.socPct.toFixed(1)}%
              </div>
              <div className="text-[10px] text-slate-300">
                {power.remainingEnergyWh.toFixed(1)} / 504 Wh
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Failsafe Threshold: 20%</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">PACK VOLTAGE</div>
              <div className="font-bold text-white text-base mt-1">
                {power.packVoltageV.toFixed(2)} V
              </div>
              <div className="text-[10px] text-slate-300">
                Nominal: 14.4V (Max: 16.8V)
              </div>
              <div className="text-[9px] text-slate-400 mt-1">T200 Safe (&lt; 20V)</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">CURRENT & POWER</div>
              <div className="font-bold text-white text-base mt-1">
                {power.currentDrawA.toFixed(2)} A
              </div>
              <div className="text-[10px] text-slate-300">
                {power.powerDrawWatts.toFixed(1)} W Draw
              </div>
              <div className="text-[9px] text-slate-400 mt-1">INA228 20-bit Coulomb</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">RUNTIME ENDURANCE</div>
              <div className="font-bold text-white text-base mt-1">
                {power.estimatedEnduranceHours.toFixed(1)} hours
              </div>
              <div className="text-[10px] text-slate-300">
                At 71W Average Cruise
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Target: 18h (Extended Pod)</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">CELL VOLTAGES (4S)</div>
              <div className="text-[11px] text-slate-200 mt-1 grid grid-cols-2 gap-0.5">
                <span>C1: {power.cellVoltages[0]}V</span>
                <span>C2: {power.cellVoltages[1]}V</span>
                <span>C3: {power.cellVoltages[2]}V</span>
                <span>C4: {power.cellVoltages[3]}V</span>
              </div>
              <div className="text-[9px] text-emerald-400 mt-1">Balance Delta &lt; 20mV</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">BMS TEMPERATURE</div>
              <div className="font-bold text-white text-base mt-1">
                {power.bmsTemperatureC.toFixed(1)}°C
              </div>
              <div className="text-[10px] text-emerald-400">
                {power.bmsFaultStatus}
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Limit: 60.0°C Cutoff</div>
            </div>
          </div>
        </div>
      )}

      {/* 3. ENVIRONMENTAL & VEHICLE SENSORS CATEGORY */}
      {(selectedCategory === 'ALL' || selectedCategory === 'ENV') && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3">
          <div className="flex items-center justify-between pb-1.5 border-b border-naval-750">
            <div className="flex items-center space-x-2">
              <Thermometer className="w-4 h-4 text-purple-400" />
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">3. ENVIRONMENTAL & PERIPHERAL SENSORS</h3>
            </div>
            <span className="text-[10px] font-mono text-slate-400">
              Seawater Physics: ρ = {sensors.waterDensityKgM3} kg/m³ | c = {sensors.acousticVelocityMps} m/s
            </span>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2 font-mono text-xs">
            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">SEAWATER TEMP</div>
              <div className="font-bold text-white text-base mt-1">
                {sensors.waterTemperatureC.toFixed(1)}°C
              </div>
              <div className="text-[9px] text-slate-400 mt-1">DS18B20 / Keller 7LD</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">OPTICAL CAMERA</div>
              <div className="font-bold text-emerald-400 text-sm mt-1">
                {sensors.opticalCameraStatus}
              </div>
              <div className="text-[10px] text-slate-300">1080p30 H.264</div>
              <div className="text-[9px] text-slate-400 mt-1">exploreHD 3.0 (400m)</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">LOW-LIGHT CAMERA</div>
              <div className="font-bold text-emerald-400 text-sm mt-1">
                {sensors.lowLightCameraStatus}
              </div>
              <div className="text-[10px] text-slate-300">0.01 Lux Sensitivity</div>
              <div className="text-[9px] text-slate-400 mt-1">Sony IMX322 Sensor</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">THERMAL SENSOR</div>
              <div className="font-bold text-amber-400 text-sm mt-1">
                DEMO MODE
              </div>
              <div className="text-[10px] text-slate-300">Simulated FLIR LWIR</div>
              <div className="text-[9px] text-slate-400 mt-1">Hardware Not Installed</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">ACOUSTIC SONAR</div>
              <div className="font-bold text-emerald-400 text-sm mt-1">
                {sensors.forwardSonarStatus}
              </div>
              <div className="text-[10px] text-slate-300">750 kHz Ping360</div>
              <div className="text-[9px] text-slate-400 mt-1">360° Sector Scanning</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">DATA STORAGE</div>
              <div className="font-bold text-white text-xs mt-1">
                NVMe: {sensors.storageNvmeFreeGb.toFixed(0)} GB Free
              </div>
              <div className="text-[10px] text-slate-300">
                SD: {(sensors.storageSdFreeMb / 1024).toFixed(1)} GB Free
              </div>
              <div className="text-[9px] text-emerald-400 mt-1">Logging Nominal</div>
            </div>
          </div>
        </div>
      )}

      {/* 4. COMMUNICATION & LINK HEALTH */}
      {(selectedCategory === 'ALL' || selectedCategory === 'COMMS') && (
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3">
          <div className="flex items-center justify-between pb-1.5 border-b border-naval-750">
            <div className="flex items-center space-x-2">
              <Radio className="w-4 h-4 text-cyan-400" />
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">4. BI-MODAL COMMUNICATION SUBSYSTEM</h3>
            </div>
            <span className="text-[10px] font-mono text-emerald-400 bg-naval-950 px-2 py-0.5 rounded border border-naval-750">
              Ground Station: {communication.groundStationStatus}
            </span>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2 font-mono text-xs">
            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">ACOUSTIC MODEM (SUBMERGED)</div>
              <div className="font-bold text-emerald-400 text-sm mt-1">
                {communication.acousticModemStatus} (64 bps)
              </div>
              <div className="text-[10px] text-slate-300">
                Queue: {communication.acousticQueueLength} frames | Last: {communication.lastAcousticTimestamp}
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Water Linked Modem-M64</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">SATCOM UPLINK (SURFACED)</div>
              <div className={`font-bold text-sm mt-1 ${communication.satcomStatus === 'SUBMERGED_DISABLED' ? 'text-slate-400' : 'text-cyan-300'}`}>
                {communication.satcomStatus}
              </div>
              <div className="text-[10px] text-slate-300">
                Attempts Remaining: {communication.satcomAttemptsRemaining} / 6
              </div>
              <div className="text-[9px] text-slate-400 mt-1">RockBLOCK 9603 Iridium SBD</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">LAST SATELLITE BURST</div>
              <div className="font-bold text-white text-xs mt-1">
                {communication.lastSatcomUplinkTime || 'NO UPLINK ON RECORD'}
              </div>
              <div className="text-[10px] text-slate-300">
                Last ACK: {communication.lastAckReceivedTime || 'N/A'}
              </div>
              <div className="text-[9px] text-slate-400 mt-1">Table 9.1 MO Alert Format</div>
            </div>

            <div className="bg-naval-850 p-2.5 rounded border border-naval-750">
              <div className="text-[10px] text-slate-400">ACK DISPOSITION CONTRACT</div>
              <div className="font-bold text-cyan-tactical text-xs mt-1">
                {communication.lastAckDisposition || 'NO PENDING ACK'}
              </div>
              <div className="text-[10px] text-slate-300">
                Gate: Releases dive upon receipt
              </div>
              <div className="text-[9px] text-slate-400 mt-1">§9.3 Mobile-Terminated 0x81</div>
            </div>
          </div>
        </div>
      )}

      {/* 5. DEDICATED LIVE TELEMETRY CHARTS */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Chart 1: Depth & Voltage */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
          <div className="flex items-center justify-between mb-2">
            <span className="font-mono text-xs font-bold text-white">DEPTH PROFILE (m) & PACK VOLTAGE (V)</span>
            <span className="text-[10px] font-mono text-slate-400">{timeRange} Window</span>
          </div>
          <div className="h-48 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData}>
                <CartesianGrid stroke="#1e3056" strokeDasharray="3 3" opacity={0.5} />
                <XAxis dataKey="time" stroke="#64748b" fontSize={10} tickLine={false} />
                <YAxis yAxisId="left" stroke="#00f0ff" fontSize={10} tickLine={false} domain={[0, 60]} />
                <YAxis yAxisId="right" orientation="right" stroke="#10b981" fontSize={10} tickLine={false} domain={[12, 18]} />
                <Tooltip contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e3056', fontSize: '11px', fontFamily: 'monospace' }} />
                <Line yAxisId="left" type="monotone" dataKey="depth" stroke="#00f0ff" strokeWidth={2} dot={false} name="Depth (m)" />
                <Line yAxisId="right" type="monotone" dataKey="voltage" stroke="#10b981" strokeWidth={1.8} dot={false} name="Voltage (V)" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Chart 2: Power Consumption & Speed */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
          <div className="flex items-center justify-between mb-2">
            <span className="font-mono text-xs font-bold text-white">TOTAL POWER DRAW (W) & SPEED (m/s)</span>
            <span className="text-[10px] font-mono text-slate-400">{timeRange} Window</span>
          </div>
          <div className="h-48 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData}>
                <CartesianGrid stroke="#1e3056" strokeDasharray="3 3" opacity={0.5} />
                <XAxis dataKey="time" stroke="#64748b" fontSize={10} tickLine={false} />
                <YAxis yAxisId="left" stroke="#f59e0b" fontSize={10} tickLine={false} domain={[40, 120]} />
                <YAxis yAxisId="right" orientation="right" stroke="#c084fc" fontSize={10} tickLine={false} domain={[0, 4]} />
                <Tooltip contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e3056', fontSize: '11px', fontFamily: 'monospace' }} />
                <Line yAxisId="left" type="monotone" dataKey="power" stroke="#f59e0b" strokeWidth={1.8} dot={false} name="Power (W)" />
                <Line yAxisId="right" type="monotone" dataKey="speed" stroke="#c084fc" strokeWidth={1.5} dot={false} name="Speed (m/s)" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};

import React, { useState } from 'react';
import {
  BarChart3,
  Pause,
  Play,
  Copy,
  Download,
  CheckCircle2,
  Filter,
  Search,
  Activity,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface TelemetryRow {
  channel: string;
  subsystem: string;
  key: string;
  value: string | number;
  unit: string;
  status: 'NOMINAL' | 'WARNING' | 'SIMULATED';
  updatedAt: string;
}

export const RealTimeTelemetry: React.FC = () => {
  const { navigation, power, timeline } = useTelemetry();

  const [isPaused, setIsPaused] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');
  const [subsystemFilter, setSubsystemFilter] = useState('ALL');
  const [copyNotice, setCopyNotice] = useState<string | null>(null);

  const telemetryRows: TelemetryRow[] = [
    { channel: 'CH-01', subsystem: 'NAVIGATION', key: 'depth', value: navigation.depth.toFixed(2), unit: 'm', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-02', subsystem: 'NAVIGATION', key: 'speed_dvl', value: navigation.speed.toFixed(2), unit: 'm/s', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-03', subsystem: 'NAVIGATION', key: 'heading_true', value: navigation.heading.toFixed(1), unit: 'deg', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-04', subsystem: 'NAVIGATION', key: 'pitch_angle', value: navigation.pitch.toFixed(1), unit: 'deg', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-05', subsystem: 'NAVIGATION', key: 'roll_angle', value: navigation.roll.toFixed(1), unit: 'deg', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-06', subsystem: 'NAVIGATION', key: 'uncertainty_1sigma', value: navigation.uncertainty1Sigma.toFixed(1), unit: 'm', status: 'WARNING', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-07', subsystem: 'POWER', key: 'battery_soc', value: power.soc.toFixed(1), unit: '%', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-08', subsystem: 'POWER', key: 'battery_voltage', value: power.voltage.toFixed(2), unit: 'V', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-09', subsystem: 'POWER', key: 'battery_current', value: power.current.toFixed(2), unit: 'A', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-10', subsystem: 'POWER', key: 'system_power_draw', value: power.powerW.toFixed(1), unit: 'W', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-11', subsystem: 'POWER', key: 'endurance_hours', value: power.enduranceHours.toFixed(1), unit: 'h', status: 'SIMULATED', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-12', subsystem: 'HULL_HEALTH', key: 'hull_pressure_internal', value: '101.3', unit: 'kPa', status: 'NOMINAL', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-13', subsystem: 'HULL_HEALTH', key: 'hull_temperature', value: '18.4', unit: '°C', status: 'NOMINAL', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-14', subsystem: 'HULL_HEALTH', key: 'bilge_leak_sensors', value: 'DRY_ALL', unit: 'flag', status: 'NOMINAL', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-15', subsystem: 'PROPULSION', key: 'thruster_port_pwm', value: '1585', unit: 'µs', status: 'NOMINAL', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-16', subsystem: 'PROPULSION', key: 'thruster_stbd_pwm', value: '1592', unit: 'µs', status: 'NOMINAL', updatedAt: timeline.elapsedFormatted },
    { channel: 'CH-17', subsystem: 'COMMS', key: 'acoustic_snr', value: '14.8', unit: 'dB', status: 'NOMINAL', updatedAt: timeline.elapsedFormatted },
  ];

  const handleCopyJson = () => {
    const jsonStr = JSON.stringify(telemetryRows, null, 2);
    navigator.clipboard.writeText(jsonStr);
    setCopyNotice('Copied telemetry snapshot to clipboard in JSON format.');
    setTimeout(() => setCopyNotice(null), 3000);
  };

  const filtered = telemetryRows.filter((r) => {
    const matchesSub = subsystemFilter === 'ALL' || r.subsystem === subsystemFilter;
    const matchesSearch = r.key.toLowerCase().includes(searchTerm.toLowerCase()) || r.channel.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesSub && matchesSearch;
  });

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <BarChart3 className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              18 · REAL-TIME MULTI-CHANNEL TELEMETRY BUS
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950 border border-purple-500/80 text-purple-300">
              1 Hz WEBSOCKET STREAM
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Streaming live telemetry channels from local FastAPI WebSocket gateway / simulation ticker
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => setIsPaused(!isPaused)}
            className={`px-3 py-1.5 rounded font-mono text-xs font-bold flex items-center space-x-1.5 transition-colors ${
              isPaused
                ? 'bg-amber-600 hover:bg-amber-500 text-white'
                : 'bg-naval-800 hover:bg-naval-700 text-slate-200 border border-naval-700'
            }`}
          >
            {isPaused ? <Play className="w-3.5 h-3.5" /> : <Pause className="w-3.5 h-3.5" />}
            <span>{isPaused ? 'RESUME STREAM' : 'PAUSE STREAM'}</span>
          </button>

          <button
            onClick={handleCopyJson}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Copy className="w-3.5 h-3.5" />
            <span>COPY JSON</span>
          </button>
        </div>
      </div>

      {copyNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{copyNotice}</span>
        </div>
      )}

      {/* Filter and Search Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
        <div className="flex items-center space-x-2">
          <Search className="w-4 h-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search channel or parameter..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white focus:outline-none focus:border-cyan-500 w-64"
          />
        </div>

        <div className="flex items-center space-x-1">
          <span className="text-slate-400 text-[10px] mr-1">SUBSYSTEM:</span>
          {['ALL', 'NAVIGATION', 'POWER', 'HULL_HEALTH', 'PROPULSION', 'COMMS'].map((sub) => (
            <button
              key={sub}
              onClick={() => setSubsystemFilter(sub)}
              className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                subsystemFilter === sub ? 'bg-cyan-600 text-white' : 'bg-naval-950 text-slate-400 hover:text-white'
              }`}
            >
              {sub.replace('_', ' ')}
            </button>
          ))}
        </div>
      </div>

      {/* Telemetry Stream Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md">
        <div className="overflow-x-auto max-h-[550px] overflow-y-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="sticky top-0 bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">CH ID</th>
                <th className="py-2 px-2">SUBSYSTEM</th>
                <th className="py-2 px-2">PARAMETER KEY</th>
                <th className="py-2 px-2">LIVE VALUE</th>
                <th className="py-2 px-2">UNIT</th>
                <th className="py-2 px-2">STATUS</th>
                <th className="py-2 px-2 text-right">LAST UPDATED</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {filtered.map((r) => (
                <tr key={r.channel} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2 px-2 font-bold text-cyan-tactical">{r.channel}</td>
                  <td className="py-2 px-2 text-slate-400">{r.subsystem}</td>
                  <td className="py-2 px-2 text-white font-mono">{r.key}</td>
                  <td className="py-2 px-2 text-base font-bold text-cyan-tactical">{r.value}</td>
                  <td className="py-2 px-2 text-slate-400">{r.unit}</td>
                  <td className="py-2 px-2">
                    <span
                      className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                        r.status === 'NOMINAL'
                          ? 'bg-emerald-950 text-emerald-300 border border-emerald-500'
                          : r.status === 'WARNING'
                          ? 'bg-amber-950 text-amber-300 border border-amber-500'
                          : 'bg-purple-950 text-purple-300 border border-purple-500'
                      }`}
                    >
                      {r.status}
                    </span>
                  </td>
                  <td className="py-2 px-2 text-right text-slate-400">{r.updatedAt}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

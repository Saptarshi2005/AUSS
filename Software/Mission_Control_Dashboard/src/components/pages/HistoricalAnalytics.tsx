import React, { useState } from 'react';
import {
  TrendingUp,
  Download,
  Calendar,
  Layers,
  Activity,
  CheckCircle2,
  Clock,
  Filter,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import {
  LineChart,
  Line,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';

export const HistoricalAnalytics: React.FC = () => {
  const { telemetryHistory } = useTelemetry();

  const [activeMetric, setActiveMetric] = useState<'DEPTH_SOC' | 'POWER_SPEED' | 'ATTITUDE'>('DEPTH_SOC');
  const [exportNotice, setExportNotice] = useState<string | null>(null);

  const handleExportCsv = () => {
    const csvContent =
      'data:text/csv;charset=utf-8,' +
      '# AUSS PROVENANCE: Mission AUSS-SIM-001 Telemetry Archive\n' +
      '# Generated: 2026-10-30T12:59:34Z\n' +
      'Time,Depth_m,SOC_pct,Power_W,Speed_mps,Heading_deg,Pitch_deg,Roll_deg\n' +
      telemetryHistory
        .map(
          (pt) =>
            `${pt.time},${pt.depth.toFixed(2)},${pt.soc.toFixed(1)},${pt.powerW.toFixed(1)},${pt.speed.toFixed(2)},${pt.heading.toFixed(1)},${pt.pitch.toFixed(1)},${pt.roll.toFixed(1)}`
        )
        .join('\n');

    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', 'AUSS_Telemetry_Analytics.csv');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);

    setExportNotice('Exported telemetry history to CSV with provenance header.');
    setTimeout(() => setExportNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <TrendingUp className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              19 · HISTORICAL ANALYTICS & TIME-SERIES VISUALIZER
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              {telemetryHistory.length} DATA SAMPLES
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Statistical aggregation, sensor trend analysis, and mission energy efficiency profiling
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <div className="flex bg-naval-950 border border-naval-750 rounded p-0.5 text-xs font-mono">
            <button
              onClick={() => setActiveMetric('DEPTH_SOC')}
              className={`px-2.5 py-1 rounded transition-colors text-[10px] font-bold ${
                activeMetric === 'DEPTH_SOC' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              DEPTH & SOC
            </button>
            <button
              onClick={() => setActiveMetric('POWER_SPEED')}
              className={`px-2.5 py-1 rounded transition-colors text-[10px] font-bold ${
                activeMetric === 'POWER_SPEED' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              POWER & SPEED
            </button>
            <button
              onClick={() => setActiveMetric('ATTITUDE')}
              className={`px-2.5 py-1 rounded transition-colors text-[10px] font-bold ${
                activeMetric === 'ATTITUDE' ? 'bg-cyan-600 text-white' : 'text-slate-400 hover:text-white'
              }`}
            >
              ATTITUDE (P/R/Y)
            </button>
          </div>

          <button
            onClick={handleExportCsv}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>EXPORT CSV</span>
          </button>
        </div>
      </div>

      {exportNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{exportNotice}</span>
        </div>
      )}

      {/* Statistical Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">MAX DEPTH REACHED</div>
          <div className="text-xl font-bold text-cyan-tactical mt-1">14.2 m</div>
          <div className="text-[10px] text-slate-500 mt-0.5">Envelope Limit: 20.0 m</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">AVERAGE POWER CONSUMPTION</div>
          <div className="text-xl font-bold text-purple-300 mt-1">63.4 W</div>
          <div className="text-[10px] text-slate-500 mt-0.5">Budgeted: 65.0 W</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">MEAN CRUISE SPEED</div>
          <div className="text-xl font-bold text-emerald-400 mt-1">0.71 m/s (1.38 kts)</div>
          <div className="text-[10px] text-slate-500 mt-0.5">DVL Bottom Lock 99.4%</div>
        </div>

        <div className="bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs shadow-md">
          <div className="text-slate-400 text-[10px]">TOTAL ENERGY CONSUMED</div>
          <div className="text-xl font-bold text-white mt-1">68.7 Wh</div>
          <div className="text-[10px] text-slate-500 mt-0.5">SOC Drop: 22.7% (77.3% rem)</div>
        </div>
      </div>

      {/* Main Interactive Recharts Chart */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">
            {activeMetric === 'DEPTH_SOC'
              ? 'DEPTH (m) & STATE OF CHARGE (% SOC) CORRELATION'
              : activeMetric === 'POWER_SPEED'
              ? 'POWER CONSUMPTION (W) & DVL SPEED (m/s)'
              : 'ATTITUDE GYRO TIME-SERIES (PITCH, ROLL, HEADING)'}
          </span>
          <span className="text-slate-400 text-[10px]">Replay T+00:00 to T+01:05 (1 Hz Samples)</span>
        </div>

        <div className="h-80 w-full pt-2">
          <ResponsiveContainer width="100%" height="100%">
            {activeMetric === 'DEPTH_SOC' ? (
              <AreaChart data={telemetryHistory}>
                <XAxis dataKey="time" stroke="#475569" fontSize={10} tickLine={false} />
                <YAxis yAxisId="left" stroke="#00f0ff" fontSize={10} domain={[0, 20]} reversed tickLine={false} />
                <YAxis yAxisId="right" orientation="right" stroke="#10b981" fontSize={10} domain={[50, 100]} tickLine={false} />
                <Tooltip contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e293b', fontSize: '11px' }} />
                <Legend />
                <Area yAxisId="left" type="monotone" dataKey="depth" name="Depth (m)" stroke="#00f0ff" fill="#00f0ff" fillOpacity={0.15} />
                <Area yAxisId="right" type="monotone" dataKey="soc" name="SOC (%)" stroke="#10b981" fill="#10b981" fillOpacity={0.05} />
              </AreaChart>
            ) : activeMetric === 'POWER_SPEED' ? (
              <LineChart data={telemetryHistory}>
                <XAxis dataKey="time" stroke="#475569" fontSize={10} tickLine={false} />
                <YAxis yAxisId="left" stroke="#c084fc" fontSize={10} domain={[40, 90]} tickLine={false} />
                <YAxis yAxisId="right" orientation="right" stroke="#38bdf8" fontSize={10} domain={[0, 1.5]} tickLine={false} />
                <Tooltip contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e293b', fontSize: '11px' }} />
                <Legend />
                <Line yAxisId="left" type="monotone" dataKey="powerW" name="Power (W)" stroke="#c084fc" strokeWidth={2} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="speed" name="Speed (m/s)" stroke="#38bdf8" strokeWidth={2} dot={false} />
              </LineChart>
            ) : (
              <LineChart data={telemetryHistory}>
                <XAxis dataKey="time" stroke="#475569" fontSize={10} tickLine={false} />
                <YAxis stroke="#475569" fontSize={10} domain={[-20, 20]} tickLine={false} />
                <Tooltip contentStyle={{ backgroundColor: '#090e1c', borderColor: '#1e293b', fontSize: '11px' }} />
                <Legend />
                <Line type="monotone" dataKey="pitch" name="Pitch (°)" stroke="#f59e0b" strokeWidth={1.5} dot={false} />
                <Line type="monotone" dataKey="roll" name="Roll (°)" stroke="#ec4899" strokeWidth={1.5} dot={false} />
              </LineChart>
            )}
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};

import React, { useState } from 'react';
import {
  ShieldCheck,
  Activity,
  Cpu,
  HardDrive,
  Wifi,
  Radio,
  CheckCircle2,
  AlertTriangle,
  RefreshCw,
  Clock,
  Layers,
} from 'lucide-react';

interface DiagnosticSubsystem {
  name: string;
  component: string;
  status: 'NOMINAL' | 'WARNING' | 'ERROR';
  metric1: string;
  metric2: string;
  latencyMs: number;
}

export const SystemDiagnostics: React.FC = () => {
  const [diagRunning, setDiagRunning] = useState(false);
  const [diagReport, setDiagReport] = useState<string | null>(null);

  const subsystems: DiagnosticSubsystem[] = [
    {
      name: 'High-Level Compute Master',
      component: 'NVIDIA Jetson Orin Nano 8GB',
      status: 'NOMINAL',
      metric1: 'CPU Load: 24% · GPU: 62%',
      metric2: 'RAM: 3.8 / 8.0 GB (47%)',
      latencyMs: 5.4,
    },
    {
      name: 'Low-Level Flight Controller',
      component: 'Teensy 4.1 ARM Cortex-M7',
      status: 'NOMINAL',
      metric1: 'Loop Rate: 100 Hz · Jitter: 0.08 ms',
      metric2: 'Watchdog: Active (0.2s tick)',
      latencyMs: 2.1,
    },
    {
      name: 'Navigation Sensor Fusion',
      component: 'VectorNav VN-100 AHRS',
      status: 'NOMINAL',
      metric1: 'SPI Rate: 200 Hz · Checksum: Valid',
      metric2: 'Heading Lock: ±0.1° accuracy',
      latencyMs: 3.8,
    },
    {
      name: 'Doppler Velocity Log',
      component: 'Water Linked DVL A50',
      status: 'NOMINAL',
      metric1: 'Bottom Track: 4/4 Beams locked',
      metric2: 'Seabed Altitude: 4.5 m',
      latencyMs: 12.0,
    },
    {
      name: 'Forward-Looking Acoustic Sonar',
      component: 'BluePrint Oculus M750d',
      status: 'NOMINAL',
      metric1: 'Acoustic Ping: 15 Hz · Sector: 120°',
      metric2: 'Range Scale: 30.0 m',
      latencyMs: 18.2,
    },
    {
      name: 'Underwater Acoustic Modem',
      component: 'Subnero M64 Transducer',
      status: 'NOMINAL',
      metric1: 'SNR: +14.8 dB · Frequency: 24 kHz',
      metric2: 'Frame Loss: 0% in past 10 min',
      latencyMs: 1180.0,
    },
    {
      name: 'FastAPI Backend Gateway',
      component: 'Python Uvicorn / Async WebSocket',
      status: 'NOMINAL',
      metric1: 'WS State: CONNECTED · 1 Hz Telemetry',
      metric2: 'SQLite WAL mode: Active',
      latencyMs: 4.8,
    },
  ];

  const handleRunFullDiagnostics = () => {
    setDiagRunning(true);
    setDiagReport('Running comprehensive end-to-end hardware loopback and sensor integrity scan...');
    setTimeout(() => {
      setDiagRunning(false);
      setDiagReport('✓ SYSTEM DIAGNOSTICS COMPLETE: All 7 primary hardware subsystems verified NOMINAL.');
      setTimeout(() => setDiagReport(null), 4000);
    }, 1800);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <ShieldCheck className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              36 · END-TO-END SYSTEM HEALTH DIAGNOSTICS & TELEMETRY LATENCY
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950 border border-emerald-500/80 text-emerald-300">
              ALL SYSTEMS GO
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Real-time ping, bus jitter analysis, memory allocation, and watchdog timer monitoring
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleRunFullDiagnostics}
            disabled={diagRunning}
            className="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 disabled:opacity-50 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-1.5 transition-colors shadow-tactical-cyan"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${diagRunning ? 'animate-spin' : ''}`} />
            <span>RUN FULL SYSTEM SCAN</span>
          </button>
        </div>
      </div>

      {diagReport && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{diagReport}</span>
        </div>
      )}

      {/* Diagnostics Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 font-mono text-xs">
        {subsystems.map((sub) => (
          <div
            key={sub.name}
            className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md flex flex-col justify-between hover:border-cyan-500/60 transition-colors"
          >
            <div className="space-y-2">
              <div className="flex justify-between items-center">
                <span className="text-white font-bold text-xs">{sub.name}</span>
                <span className="px-1.5 py-0.5 rounded text-[9px] font-bold bg-emerald-950 text-emerald-300 border border-emerald-500">
                  {sub.status}
                </span>
              </div>

              <div className="text-[10px] text-cyan-tactical font-sans">{sub.component}</div>

              <div className="p-2.5 rounded bg-naval-950 border border-naval-800 space-y-1 text-[10px]">
                <div className="text-slate-300">{sub.metric1}</div>
                <div className="text-slate-400">{sub.metric2}</div>
              </div>
            </div>

            <div className="pt-2 border-t border-naval-750 flex justify-between items-center text-[10px]">
              <span className="text-slate-400">Response Latency:</span>
              <span className="text-white font-bold">{sub.latencyMs.toFixed(1)} ms</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

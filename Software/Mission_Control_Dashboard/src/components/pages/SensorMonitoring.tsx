import React, { useState } from 'react';
import {
  Activity,
  CheckCircle2,
  AlertTriangle,
  Cpu,
  Layers,
  Zap,
  RefreshCw,
  Clock,
  Radio,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

interface SensorItem {
  id: string;
  name: string;
  model: string;
  bus: string;
  rateHz: number;
  status: 'NOMINAL' | 'DEGRADED' | 'UNINSTRUMENTED' | 'SIM_OK';
  lastLatencyMs: number;
  primaryReading: string;
  secondaryReading: string;
  errorCount: number;
}

export const SensorMonitoring: React.FC = () => {
  const { navigation, power } = useTelemetry();

  const sensors: SensorItem[] = [
    {
      id: 'SENS-01',
      name: 'Inertial Measurement Unit & AHRS',
      model: 'VectorNav VN-100',
      bus: 'SPI / RS-422 (Teensy 4.1)',
      rateHz: 200,
      status: 'SIM_OK',
      lastLatencyMs: 4.2,
      primaryReading: `Heading: ${navigation.heading.toFixed(1)}°`,
      secondaryReading: `Pitch: ${navigation.pitch.toFixed(1)}° · Roll: ${navigation.roll.toFixed(1)}°`,
      errorCount: 0,
    },
    {
      id: 'SENS-02',
      name: 'Doppler Velocity Log (DVL)',
      model: 'Water Linked DVL A50',
      bus: 'Ethernet UDP (Jetson Orin Nano)',
      rateHz: 10,
      status: 'SIM_OK',
      lastLatencyMs: 12.5,
      primaryReading: `Speed: ${navigation.speed.toFixed(2)} m/s`,
      secondaryReading: `Bottom Lock: LOCKED · Altitude: 4.5m`,
      errorCount: 0,
    },
    {
      id: 'SENS-03',
      name: 'Pressure & Depth Transducer',
      model: 'Keller 7LD / BlueRobotics Bar30',
      bus: 'I2C Bus 1 (Teensy 4.1)',
      rateHz: 50,
      status: 'SIM_OK',
      lastLatencyMs: 3.8,
      primaryReading: `Depth: ${navigation.depth.toFixed(2)} m`,
      secondaryReading: `Pressure: ${(1.0 + navigation.depth * 0.0981).toFixed(2)} bar`,
      errorCount: 0,
    },
    {
      id: 'SENS-04',
      name: 'Forward-Looking Acoustic Sonar',
      model: 'BluePrint Oculus M750d / Tritech Micron',
      bus: 'Ethernet 100BASE-T',
      rateHz: 15,
      status: 'SIM_OK',
      lastLatencyMs: 18.0,
      primaryReading: 'Range: 30m · 120° Sector',
      secondaryReading: '1 Contact Track Active',
      errorCount: 0,
    },
    {
      id: 'SENS-05',
      name: 'Optical Camera Array',
      model: 'Sony IMX477 Low-Light 12.3MP',
      bus: 'MIPI-CSI (Jetson Orin Nano)',
      rateHz: 30,
      status: 'SIM_OK',
      lastLatencyMs: 33.3,
      primaryReading: '1920×1080 @ 30 FPS',
      secondaryReading: 'H.265 Hardware Encoder Active',
      errorCount: 0,
    },
    {
      id: 'SENS-06',
      name: 'Hull Bilge Leak Sensors',
      model: 'Optical Conductance Probes (×3)',
      bus: 'Digital GPIO (Teensy 4.1)',
      rateHz: 5,
      status: 'SIM_OK',
      lastLatencyMs: 2.1,
      primaryReading: 'All 3 Zones: DRY',
      secondaryReading: 'Fwd / Mid / Aft OK',
      errorCount: 0,
    },
    {
      id: 'SENS-07',
      name: 'Pack Battery Temperature Probe',
      model: 'NTC Thermistor Array (BOM Conflict C5)',
      bus: 'Analog ADC',
      rateHz: 0,
      status: 'UNINSTRUMENTED',
      lastLatencyMs: 0,
      primaryReading: 'NOT INSTRUMENTED',
      secondaryReading: 'No sensor in handbook/BOM',
      errorCount: 0,
    },
  ];

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Activity className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              15 · INTEGRATED SENSOR SUITE & BUS TELEMETRY
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-purple-950 border border-purple-500/80 text-purple-300">
              SIMULATED TELEMETRY
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Full sensor inventory, bus protocol mapping, heartbeat status, and error counters (Handbook §5.1)
          </p>
        </div>

        <div className="font-mono text-xs text-right">
          <div className="text-slate-400 text-[10px]">TOTAL SENSORS MONITORED</div>
          <div className="text-base font-bold text-white">7 SENSORS REGISTERED</div>
        </div>
      </div>

      {/* Main Sensors Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 font-mono text-xs shadow-md">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">AVIONICS & PAYLOAD SENSOR BUS MATRIX</span>
          <span className="text-slate-400 text-[10px]">Architecture: Teensy 4.1 + Jetson Orin Nano Fusion</span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">ID</th>
                <th className="py-2 px-2">SENSOR NAME</th>
                <th className="py-2 px-2">HARDWARE MODEL</th>
                <th className="py-2 px-2">BUS INTERFACE</th>
                <th className="py-2 px-2">RATE</th>
                <th className="py-2 px-2">STATUS</th>
                <th className="py-2 px-2">PRIMARY READOUT</th>
                <th className="py-2 px-2">SECONDARY READOUT</th>
                <th className="py-2 px-2 text-right">LATENCY</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {sensors.map((s) => (
                <tr key={s.id} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2.5 px-2 font-bold text-cyan-tactical">{s.id}</td>
                  <td className="py-2.5 px-2 text-white font-sans text-xs">{s.name}</td>
                  <td className="py-2.5 px-2 text-slate-300">{s.model}</td>
                  <td className="py-2.5 px-2 text-slate-400">{s.bus}</td>
                  <td className="py-2.5 px-2">{s.rateHz > 0 ? `${s.rateHz} Hz` : '—'}</td>
                  <td className="py-2.5 px-2">
                    <span
                      className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                        s.status === 'SIM_OK'
                          ? 'bg-emerald-950 text-emerald-300 border border-emerald-500'
                          : s.status === 'UNINSTRUMENTED'
                          ? 'bg-amber-950 text-amber-300 border border-amber-500'
                          : 'bg-red-950 text-red-300 border border-red-500'
                      }`}
                    >
                      {s.status}
                    </span>
                  </td>
                  <td className="py-2.5 px-2 text-cyan-tactical font-bold">{s.primaryReading}</td>
                  <td className="py-2.5 px-2 text-slate-400 text-[10px]">{s.secondaryReading}</td>
                  <td className="py-2.5 px-2 text-right text-slate-300">
                    {s.lastLatencyMs > 0 ? `${s.lastLatencyMs.toFixed(1)} ms` : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

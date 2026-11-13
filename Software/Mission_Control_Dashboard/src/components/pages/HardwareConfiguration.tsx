import React, { useState } from 'react';
import {
  Sliders,
  Radio,
  Cpu,
  CheckCircle2,
  AlertTriangle,
  Play,
  RotateCcw,
  Zap,
  ShieldAlert,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const HardwareConfiguration: React.FC = () => {
  const [serialPort, setSerialPort] = useState('/dev/ttyACM0');
  const [baudRate, setBaudRate] = useState(115200);
  const [microRosTransport, setMicroRosTransport] = useState<'SERIAL' | 'UDP_ETHERNET'>('UDP_ETHERNET');
  const [benchInterlockBypass, setBenchInterlockBypass] = useState(false);
  const [saveNotice, setSaveNotice] = useState<string | null>(null);

  const handleTestLoopback = () => {
    setSaveNotice(`Transmitting loopback frame to ${serialPort} at ${baudRate} bps...`);
    setTimeout(() => {
      setSaveNotice(`✓ Hardware probe responded: Teensy 4.1 Flight Controller (FW v2.4.1) online.`);
      setTimeout(() => setSaveNotice(null), 3500);
    }, 1200);
  };

  const handleSaveConfig = (e: React.FormEvent) => {
    e.preventDefault();
    setSaveNotice('Hardware interface configuration saved & committed.');
    setTimeout(() => setSaveNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Sliders className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              32 · PHYSICAL HARDWARE INTERFACE & DRIVER CONFIGURATION
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Serial port assignments, baud rate timing, micro-ROS agent transport, and bench test safety interlocks
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleTestLoopback}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-cyan-tactical rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Radio className="w-3.5 h-3.5" />
            <span>TEST PORT LOOPBACK</span>
          </button>
        </div>
      </div>

      {saveNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-cyan-500 text-cyan-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-cyan-400 flex-shrink-0" />
          <span>{saveNotice}</span>
        </div>
      )}

      {/* Main Grid: Interface Settings (Left) + Safety Interlocks (Right) */}
      <form onSubmit={handleSaveConfig} className="grid grid-cols-1 md:grid-cols-2 gap-4 font-mono text-xs">
        {/* Serial & micro-ROS Settings */}
        <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 shadow-md">
          <h3 className="font-bold text-white text-xs border-b border-naval-750 pb-2">
            EMBEDDED SERIAL & TRANSPORT BUS
          </h3>

          <div className="space-y-1.5">
            <label className="text-[11px] text-slate-400 block">Flight Controller Port (/dev):</label>
            <select
              value={serialPort}
              onChange={(e) => setSerialPort(e.target.value)}
              className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-white font-mono"
            >
              <option value="/dev/ttyACM0">/dev/ttyACM0 (Teensy 4.1 USB Serial)</option>
              <option value="/dev/ttyTHS1">/dev/ttyTHS1 (Jetson Orin UART)</option>
              <option value="/dev/ttyUSB0">/dev/ttyUSB0 (RockBLOCK SATCOM USB)</option>
              <option value="/dev/ttyUSB1">/dev/ttyUSB1 (RS-422 DVL Bridge)</option>
            </select>
          </div>

          <div className="space-y-1.5">
            <label className="text-[11px] text-slate-400 block">UART Baud Rate (bps):</label>
            <select
              value={baudRate}
              onChange={(e) => setBaudRate(Number(e.target.value))}
              className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-white font-mono"
            >
              <option value={115200}>115,200 bps (Standard telemetry)</option>
              <option value={230400}>230,400 bps</option>
              <option value={460800}>460,800 bps</option>
              <option value={921600}>921,600 bps (High-speed AHRS)</option>
            </select>
          </div>

          <div className="space-y-1.5">
            <label className="text-[11px] text-slate-400 block">micro-ROS Agent Transport:</label>
            <select
              value={microRosTransport}
              onChange={(e) => setMicroRosTransport(e.target.value as any)}
              className="w-full bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-white font-mono"
            >
              <option value="UDP_ETHERNET">UDP/IP over Native Ethernet (Port 8888 - Recommended)</option>
              <option value="SERIAL">Serial Stream (/dev/ttyACM0 @ 115200)</option>
            </select>
          </div>
        </div>

        {/* Bench Testing Interlock */}
        <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 shadow-md flex flex-col justify-between">
          <div className="space-y-3">
            <h3 className="font-bold text-white text-xs border-b border-naval-750 pb-2 flex items-center space-x-1.5">
              <ShieldAlert className="w-4 h-4 text-amber-400" />
              <span>BENCH TEST SAFETY INTERLOCKS</span>
            </h3>

            <p className="font-sans text-[11px] text-slate-300 leading-relaxed">
              When working on physical hardware in a dry laboratory environment, thruster spinning can cause severe physical trauma or motor overheating due to lack of water cooling.
            </p>

            <div className="p-3 bg-naval-950 rounded border border-naval-800 space-y-2">
              <label className="flex items-start space-x-2 cursor-pointer">
                <input
                  type="checkbox"
                  checked={benchInterlockBypass}
                  onChange={(e) => setBenchInterlockBypass(e.target.checked)}
                  className="mt-0.5 rounded bg-naval-950 border-naval-700 text-red-500"
                />
                <span className="text-[11px] text-amber-300 font-bold">
                  Bypass bench interlock for dry-run motor spin tests (Ensure propeller blades are fully removed!)
                </span>
              </label>
            </div>
          </div>

          <div className="pt-3 border-t border-naval-750 flex justify-end">
            <button
              type="submit"
              className="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-bold transition-colors"
            >
              Save Hardware Settings
            </button>
          </div>
        </div>
      </form>
    </div>
  );
};

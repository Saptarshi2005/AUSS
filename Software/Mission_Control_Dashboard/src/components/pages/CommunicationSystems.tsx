import React, { useState } from 'react';
import {
  Radio,
  Wifi,
  Send,
  AlertTriangle,
  CheckCircle2,
  Layers,
  Clock,
  ShieldAlert,
  Zap,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const CommunicationSystems: React.FC = () => {
  const { navigation, power } = useTelemetry();

  const [txNotice, setTxNotice] = useState<string | null>(null);

  // 64-bit acoustic bitfield payload (8 bytes hex)
  const acousticHex = '01 02 8C 4D 03 47 A5 1F';

  const handleTransmitCommand = (cmd: string) => {
    setTxNotice(`Transmitting acoustic command '${cmd}' via Subnero M64 transducer (Frequency 24 kHz)...`);
    setTimeout(() => {
      setTxNotice(`✓ Acoustic frame acknowledged by AUSS-01. Response latency: 1.18 s.`);
      setTimeout(() => setTxNotice(null), 4000);
    }, 1400);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Radio className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              17 · MARITIME COMMUNICATIONS & ACOUSTIC TELEMETRY
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950/80 border border-emerald-500/80 text-emerald-300">
              ACOUSTIC LINK: ONLINE (ac 50s)
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Subnero M64 Underwater Modem (24 kHz) · RockBLOCK 9603 Iridium SBD (Surface SATCOM) · Handbook §6.1
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={() => handleTransmitCommand('EMERGENCY_RECALL')}
            className="px-3 py-1.5 bg-red-600 hover:bg-red-500 text-white rounded font-mono text-xs font-bold tracking-wider transition-colors shadow-tactical-red"
          >
            TRANSMIT ACOUSTIC RECALL PING
          </button>
        </div>
      </div>

      {txNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-cyan-500 text-cyan-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-cyan-400 flex-shrink-0" />
          <span>{txNotice}</span>
        </div>
      )}

      {/* Main Grid: Acoustic Modem 64-bit Bitfield (Left) + SATCOM & RF (Right) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Acoustic 64-bit Bitfield Inspector (Left 60%) */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 font-mono text-xs shadow-md">
          <div className="flex justify-between items-center border-b border-naval-750 pb-2">
            <span className="font-bold text-white text-xs">M64 ACOUSTIC BITFIELD FRAME DECODER (§6.2)</span>
            <span className="text-[10px] text-emerald-400 font-bold">SNR: +14.8 dB · BER &lt; 10⁻⁴</span>
          </div>

          <div className="bg-naval-950 p-3 rounded border border-naval-800 space-y-2">
            <div className="text-[10px] text-slate-400">RAW 64-BIT ACOUSTIC TELEMETRY PACKET (HEX):</div>
            <div className="text-base font-bold text-cyan-tactical tracking-widest">{acousticHex}</div>
          </div>

          {/* Decoded Bitfield Fields */}
          <div className="space-y-1.5 text-[11px]">
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 0–7 [0x01]:</span>
              <span className="text-white font-bold">Vehicle ID = 1 (AUSS-01)</span>
            </div>
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 8–15 [0x02]:</span>
              <span className="text-emerald-400 font-bold">Mode: AUTONOMOUS · Failsafe: NOMINAL</span>
            </div>
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 16–27 [0x08C = 140]:</span>
              <span className="text-cyan-tactical font-bold">Depth: 14.0 m</span>
            </div>
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 28–35 [0x4D = 77]:</span>
              <span className="text-purple-300 font-bold">State of Charge: 77% SOC</span>
            </div>
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 36–47 [0x003 = 3]:</span>
              <span className="text-white font-bold">Heading: 3.0° True</span>
            </div>
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 48–55 [0x47 = 71]:</span>
              <span className="text-white font-bold">DVL Speed: 0.71 m/s (71 cm/s)</span>
            </div>
            <div className="flex justify-between p-2 rounded bg-naval-950/60 border border-naval-800">
              <span className="text-slate-400">Bits 56–63 [0x1F]:</span>
              <span className="text-red-400 font-bold">Threat Flag: 1 UNVERIFIED CONTACT (DET-NO-005)</span>
            </div>
          </div>
        </div>

        {/* SATCOM & Surface RF Channels (Right 40%) */}
        <div className="lg:col-span-5 space-y-4 font-mono text-xs">
          {/* SATCOM Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md">
            <div className="flex justify-between items-center border-b border-naval-750 pb-2">
              <span className="font-bold text-white text-xs">ROCKBLOCK 9603 IRIDIUM SBD</span>
              <span className="px-2 py-0.5 rounded text-[9px] font-bold bg-amber-950 text-amber-300 border border-amber-600">
                DRY-INTERLOCKED
              </span>
            </div>

            <p className="text-[11px] text-slate-300 leading-relaxed font-sans">
              To prevent catastrophic RF power-amplifier burnout from severe impedance mismatch in seawater, the SATCOM transmitter requires a 2-second continuous dry detection on surface probes before power is enabled (Handbook §6.1).
            </p>

            <div className="p-2.5 rounded bg-naval-950 border border-naval-800 text-[11px] space-y-1">
              <div className="flex justify-between">
                <span className="text-slate-400">Transmitter Power:</span>
                <span className="text-slate-500">ISOLATED (SUBMERGED)</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Iridium Satellites in View:</span>
                <span className="text-slate-500">0 (Underwater)</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-400">Surface Broach Watchdog:</span>
                <span className="text-cyan-tactical">ARMED (Depth &lt; 0.5m)</span>
              </div>
            </div>
          </div>

          {/* RF Surface Radio Card */}
          <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md">
            <h3 className="font-bold text-xs text-white border-b border-naval-750 pb-2">
              SURFACE RF & DOCK LINKS
            </h3>

            <div className="space-y-1.5 text-[11px]">
              <div className="flex justify-between p-2 rounded bg-naval-950 border border-naval-800">
                <span className="text-slate-400">433 MHz Telemetry Link:</span>
                <span className="text-slate-500">STANDBY (SURFACE ONLY)</span>
              </div>
              <div className="flex justify-between p-2 rounded bg-naval-950 border border-naval-800">
                <span className="text-slate-400">Wi-Fi Docking Gigabit:</span>
                <span className="text-slate-500">OFFLINE (CRADLE DISENGAGED)</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

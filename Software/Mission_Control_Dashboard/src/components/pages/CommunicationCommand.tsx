import React, { useState } from 'react';
import {
  Radio,
  Satellite,
  Database,
  Send,
  CheckCircle2,
  Clock,
  Layers,
  ShieldCheck,
  AlertTriangle,
  Code,
  Lock,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { useAuth } from '../../context/AuthContext';
import { SatcomMobileOriginatedAlert, SatcomMobileTerminatedAck } from '../../types/telemetry';

export const CommunicationCommand: React.FC = () => {
  const {
    communication,
    navigation,
    power,
    satcomAlertPayload,
    satcomAckPayload,
    sendMockSatcomAck,
  } = useTelemetry();

  const { currentOperator } = useAuth();

  // Message composer state
  const [composerChannel, setComposerChannel] = useState<'ACOUSTIC' | 'SATCOM'>('ACOUSTIC');
  const [composerCommand, setComposerCommand] = useState<string>('CMD_STATION_KEEP');
  const [composerParams, setComposerParams] = useState<string>('{"loiter_duration_sec": 300}');
  const [composerStatus, setComposerStatus] = useState<string | null>(null);

  // Raw Acoustic Bit-Packing Frame (8 bytes per §7.2.2)
  const acousticHex = '0x14C802A7E14C8F01'; // Packed threat, battery, depth, lat, lon

  // Mock outbound message queue
  const [messageLog, setMessageLog] = useState([
    {
      id: 'MSG-041',
      timestamp: '14:32:15 UTC',
      channel: 'ACOUSTIC',
      direction: 'UPLINK',
      format: '8-BYTE BIT-PACKED',
      payloadHex: acousticHex,
      status: 'DELIVERED_ACK',
      details: 'Threat: USO (11), Batt: 76%, Depth: 42m, Lat: 12.9716, Lon: 80.2371',
    },
    {
      id: 'MSG-040',
      timestamp: '14:20:17 UTC',
      channel: 'ACOUSTIC',
      direction: 'UPLINK',
      format: '8-BYTE BIT-PACKED',
      payloadHex: '0x00C802A7E14C8F01',
      status: 'DELIVERED_ACK',
      details: 'Threat: Clear (00), Batt: 77%, Depth: 35m',
    },
    {
      id: 'MSG-039',
      timestamp: '11:47:04 UTC',
      channel: 'SATCOM',
      direction: 'DOWNLINK',
      format: 'IRIDIUM SBD MT (0x81)',
      payloadHex: '0x81006500000412009E4FA4F89C1D',
      status: 'DELIVERED_ACK',
      details: 'Ack Echo Seq: 1042, Disposition: 0x00 Proceed to Dock #101',
    },
  ]);

  const handleSendMessage = (e: React.FormEvent) => {
    e.preventDefault();
    setComposerStatus('Queuing message for transmission...');
    setTimeout(() => {
      setComposerStatus('Transmitting over selected channel...');
      setTimeout(() => {
        setComposerStatus('Delivered to ground gateway. Awaiting vehicle ACK.');
        setMessageLog((prev) => [
          {
            id: `MSG-${Date.now().toString().slice(-3)}`,
            timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ' UTC',
            channel: composerChannel,
            direction: 'DOWNLINK',
            format: composerChannel === 'ACOUSTIC' ? '8-BYTE BIT-PACKED' : 'IRIDIUM SBD MT',
            payloadHex: '0x434D442053544154494F4E5F4B454550',
            status: 'QUEUED_MOCK',
            details: `Command: ${composerCommand} | Operator: ${currentOperator.name}`,
          },
          ...prev,
        ]);
      }, 1200);
    }, 800);
  };

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Radio className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              BI-MODAL COMMUNICATIONS & COMMAND DISPOSITION CONSOLE
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Architecture: Submerged Acoustic (Water Linked M64) + Surface SATCOM (RockBLOCK 9603 Iridium) • Handbook Chapter 7 & 9
          </p>
        </div>

        <div className="flex items-center space-x-2 text-xs font-mono">
          <span className="px-2.5 py-1 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
            HTTP POST INGESTION: IDEMPOTENT (SEQ KEYED)
          </span>
        </div>
      </div>

      {/* TOP: Channel Status Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {/* Channel 1: Acoustic Underwater Link */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-2">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <div className="flex items-center space-x-2">
              <Radio className="w-4 h-4 text-cyan-tactical" />
              <h3 className="font-mono font-bold text-xs text-white">1. ACOUSTIC LINK (SUBMERGED)</h3>
            </div>
            <span className="text-[10px] font-mono text-emerald-400 font-bold">CONNECTED</span>
          </div>

          <div className="space-y-1.5 font-mono text-xs">
            <div className="flex justify-between">
              <span className="text-slate-400">Transceiver:</span>
              <span className="text-white font-semibold">Water Linked Modem-M64</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Carrier Frequency:</span>
              <span className="text-cyan-300">100–200 kHz (64 bps net)</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Frame Format:</span>
              <span className="text-emerald-400">8-Byte Bit-Packed Struct</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Transmit Time:</span>
              <span className="text-white">1.0s @ 64 bps (§7.2.2)</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Link SNR:</span>
              <span className="text-emerald-400 font-bold">+18 dB (Excellent)</span>
            </div>
          </div>
        </div>

        {/* Channel 2: Satellite Communications (Surface Only) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-2">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <div className="flex items-center space-x-2">
              <Satellite className="w-4 h-4 text-purple-400" />
              <h3 className="font-mono font-bold text-xs text-white">2. SATCOM UPLINK (TOPOLOGY B)</h3>
            </div>
            <span className={`text-[10px] font-mono font-bold ${
              communication.satcomStatus === 'SUBMERGED_DISABLED' ? 'text-slate-500' : 'text-cyan-tactical animate-pulse'
            }`}>
              {communication.satcomStatus}
            </span>
          </div>

          <div className="space-y-1.5 font-mono text-xs">
            <div className="flex justify-between">
              <span className="text-slate-400">Terminal:</span>
              <span className="text-white font-semibold">RockBLOCK 9603 SBD</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Frequency:</span>
              <span className="text-purple-300">1616–1626.5 MHz (L-Band)</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Surfacing Mast:</span>
              <span className="text-white">Topology B Fixed Mast (+300mm)</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Waterline Sensor:</span>
              <span className="text-amber-400">2s Continuous Dry Gate</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Attempts Limit:</span>
              <span className="text-white">6 attempts (12-min window)</span>
            </div>
          </div>
        </div>

        {/* Channel 3: Ground Ingestion & Security */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-2">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <div className="flex items-center space-x-2">
              <Database className="w-4 h-4 text-emerald-400" />
              <h3 className="font-mono font-bold text-xs text-white">3. GROUND STATION C2 INGESTION</h3>
            </div>
            <span className="text-[10px] font-mono text-emerald-400 font-bold">MUTUAL TLS ACTIVE</span>
          </div>

          <div className="space-y-1.5 font-mono text-xs">
            <div className="flex justify-between">
              <span className="text-slate-400">Ingestion Path:</span>
              <span className="text-white font-semibold">Direct HTTP POST Gateway</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Persistence Order:</span>
              <span className="text-emerald-400">Persist First, Parse Second</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Idempotency:</span>
              <span className="text-cyan-tactical">Keyed on Monotonic `seq`</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Message Auth:</span>
              <span className="text-white">HMAC SHA-256 Per-Hull Key</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400">Database:</span>
              <span className="text-slate-300">PostgreSQL Durable Timeseries</span>
            </div>
          </div>
        </div>
      </div>

      {/* DETAILED MESSAGE SCHEMAS (Table 9.1 MO Alert & 0x81 MT Ack) */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Table 9.1: Mobile-Originated Alert Schema Inspector */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <div className="flex items-center space-x-2">
              <Code className="w-4 h-4 text-cyan-tactical" />
              <h3 className="font-mono font-bold text-xs text-white">
                MOBILE-ORIGINATED LOW-BATTERY ALERT SCHEMA (TABLE 9.1)
              </h3>
            </div>
            <span className="text-[10px] font-mono text-cyan-300">Type: 0x01 (Uplink)</span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left font-mono text-[11px]">
              <thead>
                <tr className="border-b border-naval-750 text-slate-400 text-[10px]">
                  <th className="py-1 px-1.5">FIELD</th>
                  <th className="py-1 px-1.5">WIDTH</th>
                  <th className="py-1 px-1.5">DESCRIPTION / CURRENT VALUE</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">msg_type</td>
                  <td className="py-1 px-1.5 text-slate-400">1 byte</td>
                  <td className="py-1 px-1.5 text-white">0x01 (Low-Battery Alert)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">vehicle_id</td>
                  <td className="py-1 px-1.5 text-slate-400">2 bytes</td>
                  <td className="py-1 px-1.5 text-white">101 (Hull #01 AUSS-AUV)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">seq</td>
                  <td className="py-1 px-1.5 text-slate-400">4 bytes</td>
                  <td className="py-1 px-1.5 text-white">1042 (Monotonic Idempotency Key)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">timestamp</td>
                  <td className="py-1 px-1.5 text-slate-400">4 bytes</td>
                  <td className="py-1 px-1.5 text-white">Unix Epoch (GNSS Fix Derived)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">lat / lon</td>
                  <td className="py-1 px-1.5 text-slate-400">8 bytes</td>
                  <td className="py-1 px-1.5 text-white">12.9716° N / 80.2371° E (Surface Fix)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">fix_quality</td>
                  <td className="py-1 px-1.5 text-slate-400">1 byte</td>
                  <td className="py-1 px-1.5 text-white">Satellites: 9 | HDOP: 1.1</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">soc_pct</td>
                  <td className="py-1 px-1.5 text-slate-400">1 byte</td>
                  <td className="py-1 px-1.5 text-red-400 font-bold">20% (Trigger Threshold)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">dock_id</td>
                  <td className="py-1 px-1.5 text-slate-400">2 bytes</td>
                  <td className="py-1 px-1.5 text-white">Dock #101 (Seabed Gate Alpha)</td>
                </tr>
                <tr>
                  <td className="py-1 px-1.5 text-cyan-300">crc16 / hmac</td>
                  <td className="py-1 px-1.5 text-slate-400">4 bytes</td>
                  <td className="py-1 px-1.5 text-emerald-400 font-bold">CRC16: 0x7B9A (Verified)</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        {/* Acknowledgement Contract Inspector (§9.3) */}
        <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <div className="flex items-center space-x-2">
              <Lock className="w-4 h-4 text-emerald-400" />
              <h3 className="font-mono font-bold text-xs text-white">
                MOBILE-TERMINATED ACKNOWLEDGEMENT CONTRACT (§9.3)
              </h3>
            </div>
            <span className="text-[10px] font-mono text-emerald-400">Type: 0x81 (Downlink Gate)</span>
          </div>

          <div className="p-3 bg-naval-950 rounded border border-naval-750 font-mono text-xs space-y-2 text-slate-300">
            <div className="text-white font-bold text-xs">The Acknowledgement Contract Semantics:</div>
            <p className="text-[11px] leading-relaxed text-slate-300">
              The mobile-terminated reply is what releases the vehicle to dive. The AUSS accepts it only if all of the following hold:
            </p>
            <div className="space-y-1 text-[11px]">
              <div>1. <strong className="text-emerald-400">CRC16 & HMAC:</strong> Cryptographic checksum validates.</div>
              <div>2. <strong className="text-emerald-400">vehicle_id:</strong> Matches hull number #101.</div>
              <div>3. <strong className="text-emerald-400">seq echo:</strong> Matches the outstanding alert sequence (stale ACKs discarded).</div>
            </div>

            <div className="pt-1 border-t border-naval-750 text-[11px]">
              <span className="text-slate-400">Disposition Codes:</span>
              <div className="grid grid-cols-3 gap-1 mt-1 text-[10px] text-center">
                <span className="p-1 rounded bg-naval-800 border border-naval-700 text-emerald-300">0x00: Proceed Dock</span>
                <span className="p-1 rounded bg-naval-800 border border-naval-700 text-cyan-300">0x01: Redirect Dock</span>
                <span className="p-1 rounded bg-naval-800 border border-naval-700 text-amber-300">0x02: Hold Surface</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* OPERATOR MESSAGE COMPOSER & TELEMETRY LOGS */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Message Composer (5 cols) */}
        <div className="lg:col-span-5 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <h3 className="font-mono font-bold text-xs text-white">OPERATOR COMMAND COMPOSER</h3>
            <span className="px-1.5 py-0.2 rounded text-[9px] font-mono bg-naval-800 text-amber-300 border border-amber-500/30">
              MOCK SERVICE ONLY (NO LIVE WEAPON/THRUST)
            </span>
          </div>

          <form onSubmit={handleSendMessage} className="space-y-3 font-mono text-xs">
            <div>
              <label className="text-slate-400 block mb-1">Transmission Channel:</label>
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => setComposerChannel('ACOUSTIC')}
                  className={`p-2 rounded border text-center transition-colors ${
                    composerChannel === 'ACOUSTIC'
                      ? 'bg-cyan-600 text-white font-bold border-cyan-400'
                      : 'bg-naval-850 border-naval-750 text-slate-400'
                  }`}
                >
                  ACOUSTIC (SUBMERGED)
                </button>
                <button
                  type="button"
                  onClick={() => setComposerChannel('SATCOM')}
                  className={`p-2 rounded border text-center transition-colors ${
                    composerChannel === 'SATCOM'
                      ? 'bg-purple-600 text-white font-bold border-purple-400'
                      : 'bg-naval-850 border-naval-750 text-slate-400'
                  }`}
                >
                  SATCOM (SURFACED)
                </button>
              </div>
            </div>

            <div>
              <label className="text-slate-400 block mb-1">Command Opcode:</label>
              <select
                value={composerCommand}
                onChange={(e) => setComposerCommand(e.target.value)}
                className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-white font-mono text-xs"
              >
                <option value="CMD_STATION_KEEP">CMD_STATION_KEEP (Hover on coordinates)</option>
                <option value="CMD_SURFACE_FOR_FIX">CMD_SURFACE_FOR_FIX (Ascend for GNSS update)</option>
                <option value="CMD_DIVERT_DOCK_102">CMD_DIVERT_DOCK_102 (Redirect to alternate cradle)</option>
                <option value="CMD_EMERGENCY_BUOYANCY">CMD_EMERGENCY_BUOYANCY (Blow VBE positive)</option>
              </select>
            </div>

            <div>
              <label className="text-slate-400 block mb-1">JSON Payload Arguments:</label>
              <textarea
                rows={2}
                value={composerParams}
                onChange={(e) => setComposerParams(e.target.value)}
                className="w-full bg-naval-950 border border-naval-700 rounded p-2 text-cyan-300 font-mono text-xs"
              />
            </div>

            {composerStatus && (
              <div className="p-2 rounded bg-naval-950 border border-cyan-500/40 text-[11px] text-cyan-300">
                {composerStatus}
              </div>
            )}

            <button
              type="submit"
              className="w-full py-2 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-mono font-bold text-xs flex items-center justify-center space-x-1.5 transition-colors shadow-tactical-cyan"
            >
              <Send className="w-3.5 h-3.5" />
              <span>TRANSMIT COMMAND TO VEHICLE QUEUE</span>
            </button>
          </form>
        </div>

        {/* Message Log Table (7 cols) */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-1.5">
            <h3 className="font-mono font-bold text-xs text-white">TRANSMISSION MESSAGE LOG</h3>
            <span className="text-[10px] font-mono text-slate-400">Total Frames Logged: {messageLog.length}</span>
          </div>

          <div className="space-y-2 max-h-72 overflow-y-auto pr-1">
            {messageLog.map((msg) => (
              <div
                key={msg.id}
                className="p-2.5 rounded bg-naval-850 border border-naval-750 text-xs font-mono space-y-1"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-2">
                    <span className="font-bold text-white text-[11px]">{msg.id}</span>
                    <span className={`px-1.5 py-0.2 rounded text-[9px] font-bold ${
                      msg.channel === 'ACOUSTIC' ? 'bg-cyan-950 text-cyan-300 border border-cyan-800' : 'bg-purple-950 text-purple-300 border border-purple-800'
                    }`}>
                      {msg.channel} ({msg.direction})
                    </span>
                  </div>
                  <span className="text-slate-400 text-[10px]">{msg.timestamp}</span>
                </div>

                <div className="text-slate-200 text-[11px]">{msg.details}</div>

                <div className="flex justify-between items-center text-[10px] text-slate-400 pt-1 border-t border-naval-750/50">
                  <span className="text-cyan-400/80">Hex: {msg.payloadHex}</span>
                  <span className="text-emerald-400 font-bold">{msg.status}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

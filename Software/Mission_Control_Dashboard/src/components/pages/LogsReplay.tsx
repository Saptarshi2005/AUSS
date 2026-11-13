import React, { useState } from 'react';
import {
  History,
  Search,
  Filter,
  Download,
  Play,
  Pause,
  RotateCcw,
  Calendar,
  Layers,
  FileSpreadsheet,
  FileText,
  Clock,
  ShieldAlert,
  Sliders,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { SystemEvent } from '../../types/telemetry';

export const LogsReplay: React.FC = () => {
  const { events, telemetryHistory, threats } = useTelemetry();

  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('ALL');
  const [selectedSeverity, setSelectedSeverity] = useState<string>('ALL');
  const [selectedEvent, setSelectedEvent] = useState<SystemEvent | null>(events[0] || null);

  // Replay State
  const [isReplaying, setIsReplaying] = useState(false);
  const [replayIndex, setReplayIndex] = useState(45);
  const [replaySpeed, setReplaySpeed] = useState<number>(1);

  // Filter events
  const filteredEvents = events.filter((e) => {
    const matchesSearch = e.description.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          e.subsystem.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          e.id.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCategory = selectedCategory === 'ALL' || e.category === selectedCategory;
    const matchesSeverity = selectedSeverity === 'ALL' || e.severity === selectedSeverity;
    return matchesSearch && matchesCategory && matchesSeverity;
  });

  // Export to CSV
  const exportToCSV = () => {
    const headers = ['ID', 'Timestamp', 'Category', 'Severity', 'Description', 'Subsystem', 'Acknowledged'];
    const rows = filteredEvents.map(e => [
      e.id,
      `"${e.timestamp}"`,
      e.category,
      e.severity,
      `"${e.description.replace(/"/g, '""')}"`,
      `"${e.subsystem}"`,
      e.acknowledged ? 'TRUE' : 'FALSE'
    ]);

    const csvContent = 'data:text/csv;charset=utf-8,' + [headers.join(','), ...rows.map(r => r.join(','))].join('\n');
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', `AUSS_Mission_Audit_Logs_${new Date().toISOString().slice(0, 10)}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  // Export to JSON
  const exportToJSON = () => {
    const jsonContent = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(filteredEvents, null, 2));
    const link = document.createElement('a');
    link.setAttribute('href', jsonContent);
    link.setAttribute('download', `AUSS_Mission_Audit_Logs_${new Date().toISOString().slice(0, 10)}.json`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  const currentReplayPoint = telemetryHistory[replayIndex] || telemetryHistory[0];

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <History className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              MISSION AUDIT LOGS, HISTORICAL REPLAY & DATA OFF-LOAD
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Durable Event Ingestion Store • Synchronized Dive Playback • CSV / JSON Export Engine
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={exportToCSV}
            className="px-3 py-1.5 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/40 text-xs font-mono font-semibold flex items-center space-x-1.5 transition-colors"
          >
            <FileSpreadsheet className="w-3.5 h-3.5" />
            <span>EXPORT CSV</span>
          </button>
          <button
            onClick={exportToJSON}
            className="px-3 py-1.5 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/40 text-xs font-mono font-semibold flex items-center space-x-1.5 transition-colors"
          >
            <FileText className="w-3.5 h-3.5" />
            <span>EXPORT JSON</span>
          </button>
        </div>
      </div>

      {/* 1. SYNCHRONIZED DIVE REPLAY SCRUBBER */}
      <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3.5 shadow-md space-y-3 font-mono text-xs">
        <div className="flex items-center justify-between border-b border-naval-750 pb-2">
          <div className="flex items-center space-x-2">
            <Clock className="w-4 h-4 text-cyan-tactical" />
            <span className="font-bold text-white text-xs">HISTORICAL DIVE SCRUBBER & SYNC PLAYBACK</span>
          </div>
          <div className="flex items-center space-x-2 text-[11px]">
            <span className="text-slate-400">Replay Time:</span>
            <span className="text-cyan-tactical font-bold">{currentReplayPoint?.time}</span>
            <span className="text-slate-400">({replayIndex + 1}/{telemetryHistory.length})</span>
          </div>
        </div>

        {/* Scrub Slider */}
        <div className="space-y-1">
          <input
            type="range"
            min="0"
            max={telemetryHistory.length - 1}
            value={replayIndex}
            onChange={(e) => setReplayIndex(Number(e.target.value))}
            className="w-full accent-cyan-400 bg-naval-950 rounded h-2 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-slate-500">
            <span>DIVE INGRESS (T - 90m)</span>
            <span>SECTOR 4 PATROL</span>
            <span>SURFACE / CURRENT (T - 0m)</span>
          </div>
        </div>

        {/* Playback Controls & Replay Quick State */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-3 pt-1">
          <div className="flex items-center space-x-2">
            <button
              onClick={() => setIsReplaying(!isReplaying)}
              className="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs flex items-center space-x-1.5 shadow-tactical-cyan"
            >
              {isReplaying ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
              <span>{isReplaying ? 'PAUSE REPLAY' : 'PLAY REPLAY'}</span>
            </button>
            <button
              onClick={() => setReplayIndex(0)}
              className="p-1.5 rounded bg-naval-800 hover:bg-naval-750 text-slate-300 border border-naval-700"
              title="Reset to Dive Start"
            >
              <RotateCcw className="w-4 h-4" />
            </button>

            {/* Speed Multiplier */}
            <div className="flex bg-naval-950 rounded border border-naval-750 p-0.5 text-[10px]">
              {[1, 2, 5, 10].map((spd) => (
                <button
                  key={spd}
                  onClick={() => setReplaySpeed(spd)}
                  className={`px-2 py-0.5 rounded ${
                    replaySpeed === spd ? 'bg-naval-750 text-cyan-tactical font-bold' : 'text-slate-400'
                  }`}
                >
                  {spd}x
                </button>
              ))}
            </div>
          </div>

          {/* Point Readout */}
          <div className="flex items-center space-x-4 text-xs font-mono bg-naval-950 px-3 py-1.5 rounded border border-naval-750">
            <div>Depth: <strong className="text-cyan-tactical">{currentReplayPoint?.depth}m</strong></div>
            <div>Battery: <strong className="text-emerald-400">{currentReplayPoint?.battery}%</strong></div>
            <div>Speed: <strong className="text-white">{currentReplayPoint?.speed} m/s</strong></div>
            <div>Temp: <strong className="text-purple-300">{currentReplayPoint?.temperature}°C</strong></div>
          </div>
        </div>
      </div>

      {/* 2. LOG EXPLORER & EVENT INSPECTOR */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Left Column: Filterable Event Table (8 cols) */}
        <div className="lg:col-span-8 bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md space-y-3">
          {/* Search & Filter Toolbar */}
          <div className="flex flex-col sm:flex-row gap-2 justify-between">
            <div className="relative flex-1">
              <Search className="w-4 h-4 text-slate-400 absolute left-2.5 top-2.5" />
              <input
                type="text"
                placeholder="Search events, subsystems, threat tags, IDs..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full bg-naval-950 border border-naval-700 rounded pl-9 pr-3 py-1.5 text-xs font-sans text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500"
              />
            </div>

            <div className="flex space-x-2 text-xs font-mono">
              <select
                value={selectedCategory}
                onChange={(e) => setSelectedCategory(e.target.value)}
                className="bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-white"
              >
                <option value="ALL">ALL CATEGORIES</option>
                <option value="NAVIGATION">NAVIGATION</option>
                <option value="POWER">POWER</option>
                <option value="SENSOR">SENSOR</option>
                <option value="COMMUNICATION">COMMUNICATION</option>
                <option value="SAFETY">SAFETY</option>
                <option value="AI_THREAT">AI THREAT</option>
              </select>

              <select
                value={selectedSeverity}
                onChange={(e) => setSelectedSeverity(e.target.value)}
                className="bg-naval-950 border border-naval-700 rounded px-2.5 py-1.5 text-white"
              >
                <option value="ALL">ALL SEVERITIES</option>
                <option value="CRITICAL">CRITICAL</option>
                <option value="WARNING">WARNING</option>
                <option value="ADVISORY">ADVISORY</option>
                <option value="INFO">INFO</option>
              </select>
            </div>
          </div>

          {/* Table */}
          <div className="overflow-x-auto max-h-96 overflow-y-auto">
            <table className="w-full text-left font-mono text-[11px]">
              <thead className="sticky top-0 bg-naval-900 border-b border-naval-750 text-slate-400 text-[10px]">
                <tr>
                  <th className="py-2 px-2">ID</th>
                  <th className="py-2 px-2">TIMESTAMP</th>
                  <th className="py-2 px-2">SEVERITY</th>
                  <th className="py-2 px-2">CATEGORY</th>
                  <th className="py-2 px-2">DESCRIPTION</th>
                  <th className="py-2 px-2">SUBSYSTEM</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-naval-800">
                {filteredEvents.map((evt) => {
                  const isSelected = selectedEvent?.id === evt.id;
                  return (
                    <tr
                      key={evt.id}
                      onClick={() => setSelectedEvent(evt)}
                      className={`hover:bg-naval-850 cursor-pointer transition-colors ${
                        isSelected ? 'bg-naval-800' : ''
                      }`}
                    >
                      <td className="py-2 px-2 font-bold text-cyan-tactical">{evt.id}</td>
                      <td className="py-2 px-2 text-slate-300">{evt.timestamp}</td>
                      <td className="py-2 px-2">
                        <span className={`px-1.5 py-0.2 rounded text-[9px] font-bold ${
                          evt.severity === 'CRITICAL'
                            ? 'bg-red-500/20 text-red-400 border border-red-500/40'
                            : evt.severity === 'WARNING'
                            ? 'bg-amber-500/20 text-amber-400 border border-amber-500/40'
                            : 'bg-cyan-500/10 text-cyan-300'
                        }`}>
                          {evt.severity}
                        </span>
                      </td>
                      <td className="py-2 px-2 text-slate-300">{evt.category}</td>
                      <td className="py-2 px-2 text-slate-200 font-sans text-xs max-w-xs truncate">
                        {evt.description}
                      </td>
                      <td className="py-2 px-2 text-slate-400">{evt.subsystem}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>

        {/* Right Column: Event Detail Inspector Drawer (4 cols) */}
        <div className="lg:col-span-4 bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-3 font-mono text-xs shadow-md">
          <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1.5 flex items-center space-x-1.5">
            <ShieldAlert className="w-4 h-4 text-cyan-tactical" />
            <span>EVENT METADATA INSPECTOR</span>
          </h3>

          {selectedEvent ? (
            <div className="space-y-2.5 text-slate-300 text-[11px]">
              <div>
                <span className="text-slate-400 block text-[10px]">EVENT RECORD ID:</span>
                <span className="font-bold text-white text-sm">{selectedEvent.id}</span>
              </div>

              <div>
                <span className="text-slate-400 block text-[10px]">TIMESTAMP:</span>
                <span className="text-white">{selectedEvent.timestamp}</span>
              </div>

              <div>
                <span className="text-slate-400 block text-[10px]">SEVERITY / CATEGORY:</span>
                <span className="text-red-400 font-bold">{selectedEvent.severity}</span> • <span>{selectedEvent.category}</span>
              </div>

              <div className="p-2.5 rounded bg-naval-950 border border-naval-750">
                <span className="text-slate-400 block text-[10px] mb-1">EVENT DESCRIPTION:</span>
                <p className="font-sans text-xs text-white leading-relaxed">
                  {selectedEvent.description}
                </p>
              </div>

              <div>
                <span className="text-slate-400 block text-[10px]">ORIGINATING SUBSYSTEM:</span>
                <span className="text-cyan-300">{selectedEvent.subsystem}</span>
              </div>

              {selectedEvent.actionRequired && (
                <div className="p-2 rounded bg-amber-950/40 border border-amber-500/40 text-amber-300 text-[10px]">
                  <strong>Recommended Action:</strong> {selectedEvent.actionRequired}
                </div>
              )}

              <div className="pt-2 border-t border-naval-750 text-[10px] text-slate-400">
                Audit Status: {selectedEvent.acknowledged ? `Acknowledged by ${selectedEvent.acknowledgedBy || 'Operator'}` : 'Pending Acknowledgment'}
              </div>
            </div>
          ) : (
            <div className="text-slate-500 text-center py-8">Select an event record to inspect metadata.</div>
          )}
        </div>
      </div>
    </div>
  );
};

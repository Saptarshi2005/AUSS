import React, { useState } from 'react';
import {
  Target,
  ShieldAlert,
  CheckCircle2,
  XCircle,
  AlertTriangle,
  Cpu,
  Layers,
  Sliders,
  Filter,
  Eye,
  Scan,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { useAuth } from '../../context/AuthContext';
import { ThreatDetectionRecord, ThreatReviewStatus } from '../../types/hardware';

export const ThreatDetection: React.FC = () => {
  const { threats, reviewThreat, operatingMode } = useTelemetry();
  const { currentOperator } = useAuth();

  const [selectedThreat, setSelectedThreat] = useState<ThreatDetectionRecord>(threats[0] || null);
  const [filterStatus, setFilterStatus] = useState<'ALL' | 'UNVERIFIED' | 'CONFIRMED' | 'FALSE_POSITIVE'>('ALL');

  const filteredThreats = threats.filter((t) => {
    if (filterStatus === 'ALL') return true;
    if (filterStatus === 'UNVERIFIED') return t.reviewStatus === 'UNVERIFIED';
    if (filterStatus === 'CONFIRMED') return t.reviewStatus === 'CONFIRMED_HOSTILE' || t.reviewStatus === 'CONFIRMED_NEUTRAL';
    if (filterStatus === 'FALSE_POSITIVE') return t.reviewStatus === 'FALSE_POSITIVE';
    return true;
  });

  const handleReviewAction = (status: ThreatReviewStatus) => {
    if (!selectedThreat) return;
    reviewThreat(selectedThreat.id, status, currentOperator.name);
    // Update local selected state
    setSelectedThreat((prev) => ({
      ...prev,
      reviewStatus: status,
      reviewedBy: currentOperator.name,
      reviewTimestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ' UTC',
    }));
  };

  return (
    <div className="p-4 space-y-4 font-sans text-slate-100 select-none pb-8">
      {/* Header Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded-lg p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Target className="w-5 h-5 text-red-400 animate-pulse" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              AI-ASSISTED UNDERWATER OBJECT & ANOMALY DETECTION
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Model: YOLOv8n-underwater • Runtime: NVIDIA TensorRT 8.6 (FP16 Quantized) • Host: Jetson Orin Nano (32 FPS) • Handbook §6.4 & §6.5
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <span className="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 border border-amber-500/40 font-mono text-xs font-semibold">
            {operatingMode === 'SIMULATION' ? 'SIMULATED INFERENCE PIPELINE' : 'LIVE TENSORRT RUNTIME'}
          </span>
        </div>
      </div>

      {/* Main Grid: Left Detection Viewer (7 cols) + Right Detection History (5 cols) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Left Column: Visual Detection Viewer with Bounding Overlays */}
        <div className="lg:col-span-7 bg-naval-900 border border-naval-700/80 rounded-lg p-4 space-y-3 shadow-md">
          <div className="flex items-center justify-between border-b border-naval-750 pb-2">
            <div className="flex items-center space-x-2">
              <span className="w-2.5 h-2.5 rounded-full bg-red-500 animate-pulse" />
              <span className="font-mono font-bold text-xs text-white">
                INSPECTING CONTACT: {selectedThreat ? selectedThreat.id : 'NO CONTACT SELECTED'}
              </span>
            </div>
            <span className="text-[10px] font-mono text-slate-400">
              Sensor Source: {selectedThreat?.sensorSource}
            </span>
          </div>

          {selectedThreat && (
            <div className="space-y-3">
              {/* Image / Sonar Target Viewport */}
              <div className="relative h-80 w-full rounded-lg bg-naval-950 border border-naval-700 overflow-hidden flex items-center justify-center">
                {/* Sonar / Optical Background simulation */}
                <div className="absolute inset-0 bg-radial-gradient from-blue-950/60 to-naval-950" />
                
                {/* Concentric distance graticule */}
                <div className="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
                  <div className="w-48 h-48 rounded-full border border-cyan-400" />
                  <div className="w-64 h-64 rounded-full border border-cyan-400 absolute" />
                </div>

                {/* Simulated Target Bounding Box */}
                <div
                  className="absolute border-2 border-red-500 bg-red-500/25 rounded shadow-tactical-red transition-all duration-300 flex flex-col justify-between p-1.5"
                  style={{
                    left: `${selectedThreat.boundingBox.x}%`,
                    top: `${selectedThreat.boundingBox.y}%`,
                    width: `${selectedThreat.boundingBox.width}%`,
                    height: `${selectedThreat.boundingBox.height}%`,
                  }}
                >
                  <div className="flex justify-between items-center text-[10px] font-mono font-bold text-white bg-red-900/90 px-1 rounded">
                    <span>{selectedThreat.category}</span>
                    <span>{selectedThreat.confidencePct}%</span>
                  </div>

                  <div className="text-[9px] font-mono text-cyan-200 bg-naval-950/80 px-1 rounded self-start">
                    R: {selectedThreat.estimatedRangeM}m | B: {selectedThreat.bearingDeg}°
                  </div>
                </div>
              </div>

              {/* Technical Detection Metadata */}
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 font-mono text-xs">
                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">CLASSIFICATION</div>
                  <div className="font-bold text-red-300 text-xs mt-0.5">
                    {selectedThreat.category}
                  </div>
                  <div className="text-[9px] text-slate-400">Non-definitive prediction</div>
                </div>

                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">CONFIDENCE</div>
                  <div className="font-bold text-white text-xs mt-0.5">
                    {selectedThreat.confidencePct}%
                  </div>
                  <div className="text-[9px] text-emerald-400">&gt; 85% Model Threshold</div>
                </div>

                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">ESTIMATED RANGE</div>
                  <div className="font-bold text-white text-xs mt-0.5">
                    {selectedThreat.estimatedRangeM} meters
                  </div>
                  <div className="text-[9px] text-cyan-300">Bearing: {selectedThreat.bearingDeg}°</div>
                </div>

                <div className="bg-naval-850 p-2 rounded border border-naval-750">
                  <div className="text-[10px] text-slate-400">REVIEW STATUS</div>
                  <div className={`font-bold text-xs mt-0.5 ${
                    selectedThreat.reviewStatus === 'UNVERIFIED'
                      ? 'text-amber-400 animate-pulse'
                      : selectedThreat.reviewStatus === 'CONFIRMED_HOSTILE'
                      ? 'text-red-400'
                      : 'text-emerald-400'
                  }`}>
                    {selectedThreat.reviewStatus}
                  </div>
                  <div className="text-[9px] text-slate-400">{selectedThreat.reviewedBy || 'Pending Review'}</div>
                </div>
              </div>

              {/* Operator Action Decision Controls */}
              <div className="p-3 bg-naval-950 rounded-lg border border-naval-750 space-y-2">
                <div className="flex items-center justify-between text-xs font-mono">
                  <span className="font-bold text-white">OPERATOR VERIFICATION DECISION:</span>
                  <span className="text-slate-400 text-[10px]">Logged to Audit Trail</span>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                  <button
                    onClick={() => handleReviewAction('CONFIRMED_HOSTILE')}
                    className="py-1.5 px-2 rounded bg-red-600 hover:bg-red-500 text-white font-mono font-bold text-xs transition-colors shadow-tactical-red"
                  >
                    CONFIRM HOSTILE
                  </button>
                  <button
                    onClick={() => handleReviewAction('CONFIRMED_NEUTRAL')}
                    className="py-1.5 px-2 rounded bg-naval-800 hover:bg-naval-750 text-slate-200 border border-naval-700 font-mono text-xs transition-colors"
                  >
                    MARK NEUTRAL
                  </button>
                  <button
                    onClick={() => handleReviewAction('FALSE_POSITIVE')}
                    className="py-1.5 px-2 rounded bg-naval-800 hover:bg-naval-750 text-amber-300 border border-naval-700 font-mono text-xs transition-colors"
                  >
                    FALSE POSITIVE
                  </button>
                  <button
                    onClick={() => handleReviewAction('ESCALATED')}
                    className="py-1.5 px-2 rounded bg-purple-600 hover:bg-purple-500 text-white font-mono font-bold text-xs transition-colors"
                  >
                    ESCALATE C2
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Right Column: Detection Log & Pipeline Architecture (5 cols) */}
        <div className="lg:col-span-5 space-y-4">
          {/* Contact History List */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 shadow-md">
            <div className="flex items-center justify-between mb-2 pb-1.5 border-b border-naval-750">
              <h3 className="font-mono font-bold text-xs tracking-wider text-white">CONTACT LOG & AUDIT</h3>
              <div className="flex space-x-1 text-[10px] font-mono">
                {(['ALL', 'UNVERIFIED', 'CONFIRMED', 'FALSE_POSITIVE'] as const).map((st) => (
                  <button
                    key={st}
                    onClick={() => setFilterStatus(st)}
                    className={`px-1.5 py-0.5 rounded ${
                      filterStatus === st ? 'bg-cyan-600 text-white font-bold' : 'bg-naval-800 text-slate-400'
                    }`}
                  >
                    {st === 'FALSE_POSITIVE' ? 'FP' : st}
                  </button>
                ))}
              </div>
            </div>

            <div className="space-y-2 max-h-72 overflow-y-auto pr-1">
              {filteredThreats.map((t) => {
                const isSelected = selectedThreat?.id === t.id;
                return (
                  <button
                    key={t.id}
                    onClick={() => setSelectedThreat(t)}
                    className={`w-full text-left p-2.5 rounded text-xs font-mono transition-all border ${
                      isSelected
                        ? 'bg-naval-750 border-red-500/80 shadow-tactical-red text-white'
                        : 'bg-naval-850 border-naval-750 text-slate-300 hover:bg-naval-800'
                    }`}
                  >
                    <div className="flex items-center justify-between mb-1">
                      <span className="font-bold text-white text-[11px]">{t.id}</span>
                      <span className="text-[10px] text-slate-400">{t.timestamp}</span>
                    </div>

                    <div className="flex items-center justify-between">
                      <div className="font-bold text-red-300 text-xs">{t.category}</div>
                      <div className="text-[10px] text-cyan-300">{t.confidencePct}% Conf</div>
                    </div>

                    <div className="flex items-center justify-between text-[10px] text-slate-400 mt-1">
                      <span>R: {t.estimatedRangeM}m • B: {t.bearingDeg}°</span>
                      <span className={`px-1 rounded font-bold ${
                        t.reviewStatus === 'UNVERIFIED'
                          ? 'text-amber-400 bg-amber-950/40'
                          : t.reviewStatus === 'CONFIRMED_HOSTILE'
                          ? 'text-red-400 bg-red-950/40'
                          : 'text-emerald-400 bg-emerald-950/40'
                      }`}>
                        {t.reviewStatus}
                      </span>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Model Pipeline Specs (Handbook §6.4) */}
          <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-3 space-y-2 font-mono text-xs shadow-md">
            <h3 className="font-bold text-xs tracking-wider text-white border-b border-naval-750 pb-1 flex items-center space-x-1.5">
              <Cpu className="w-4 h-4 text-cyan-tactical" />
              <span>EMBEDDED INFERENCE SPECIFICATIONS</span>
            </h3>

            <div className="text-[11px] text-slate-300 space-y-1">
              <div>• Architecture: Ultralytics YOLOv8n (marine trained)</div>
              <div>• Quantization: NVIDIA TensorRT 8.6 FP16</div>
              <div>• Latency: 14.2 ms per frame (32.5 FPS sustained)</div>
              <div>• Input Shape: 640 × 640 × 3 (Acoustic / Optical)</div>
              <div>• NMS IoU Threshold: 0.45 • Confidence: 0.60</div>
              <div>• GPU Memory Footprint: 1.4 GB on Jetson Orin Nano</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

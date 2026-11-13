import React from 'react';
import { X, ShieldAlert, AlertTriangle, Info, CheckCircle2, Volume2, Shield } from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';
import { useAuth } from '../../context/AuthContext';

interface AlertsDrawerProps {
  isOpen: boolean;
  onClose: () => void;
}

export const AlertsDrawer: React.FC<AlertsDrawerProps> = ({ isOpen, onClose }) => {
  const { events, acknowledgeEvent } = useTelemetry();
  const { currentOperator } = useAuth();

  if (!isOpen) return null;

  return (
    <div className="fixed inset-y-0 right-0 w-96 bg-naval-900 border-l border-naval-700 shadow-2xl z-50 flex flex-col font-sans select-none">
      {/* Header */}
      <div className="h-16 px-4 bg-naval-950 border-b border-naval-750 flex items-center justify-between">
        <div className="flex items-center space-x-2.5">
          <ShieldAlert className="w-5 h-5 text-red-400" />
          <h3 className="font-mono font-bold text-sm tracking-wide text-white">TACTICAL ALERTS DRAWER</h3>
        </div>
        <button
          onClick={onClose}
          className="p-1 rounded bg-naval-850 hover:bg-naval-800 text-slate-400 hover:text-white"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      {/* Alerts List */}
      <div className="flex-1 overflow-y-auto p-4 space-y-3">
        {events.map((evt) => {
          const isCritical = evt.severity === 'CRITICAL';
          const isWarning = evt.severity === 'WARNING';
          const isAdvisory = evt.severity === 'ADVISORY';

          return (
            <div
              key={evt.id}
              className={`p-3 rounded-lg border text-xs transition-all ${
                isCritical
                  ? 'bg-red-950/30 border-red-500/50 text-red-200'
                  : isWarning
                  ? 'bg-amber-950/30 border-amber-500/50 text-amber-200'
                  : isAdvisory
                  ? 'bg-blue-950/30 border-blue-500/40 text-blue-200'
                  : 'bg-naval-850 border-naval-700 text-slate-300'
              }`}
            >
              <div className="flex items-center justify-between mb-1.5 font-mono text-[10px]">
                <div className="flex items-center space-x-1.5 font-bold">
                  {isCritical ? (
                    <ShieldAlert className="w-3.5 h-3.5 text-red-400 animate-pulse" />
                  ) : isWarning ? (
                    <AlertTriangle className="w-3.5 h-3.5 text-amber-400" />
                  ) : (
                    <Info className="w-3.5 h-3.5 text-cyan-400" />
                  )}
                  <span>[{evt.severity}]</span>
                  <span className="text-slate-400">{evt.category}</span>
                </div>
                <span className="text-slate-400">{evt.timestamp}</span>
              </div>

              <p className="text-[11px] leading-relaxed mb-2 font-sans font-medium text-slate-100">
                {evt.description}
              </p>

              <div className="text-[10px] text-slate-400 font-mono mb-2">
                Subsystem: <span className="text-cyan-300">{evt.subsystem}</span>
              </div>

              {evt.actionRequired && (
                <div className="p-1.5 rounded bg-naval-950/80 border border-naval-750 text-[10px] text-amber-300 font-mono mb-2">
                  Action: {evt.actionRequired}
                </div>
              )}

              <div className="flex items-center justify-between pt-1 border-t border-naval-750/50">
                {evt.acknowledged ? (
                  <span className="flex items-center space-x-1 text-[10px] text-emerald-400 font-mono">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                    <span>ACK by {evt.acknowledgedBy || 'Operator'}</span>
                  </span>
                ) : (
                  <button
                    onClick={() => acknowledgeEvent(evt.id, currentOperator.name)}
                    className="px-2.5 py-1 rounded bg-naval-750 hover:bg-naval-700 text-cyan-tactical border border-cyan-500/40 font-mono text-[10px] font-semibold transition-colors"
                  >
                    ACKNOWLEDGE
                  </button>
                )}
                <span className="text-[10px] text-slate-400 font-mono">ID: {evt.id}</span>
              </div>
            </div>
          );
        })}
      </div>

      {/* Footer */}
      <div className="p-3 bg-naval-950 border-t border-naval-750 text-center font-mono text-[10px] text-slate-400">
        Naval Safety Standard: All critical alarms must be acknowledged within 60s.
      </div>
    </div>
  );
};

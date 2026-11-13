import React, { useState } from 'react';
import {
  Wrench,
  CheckCircle2,
  AlertTriangle,
  Calendar,
  Clock,
  Plus,
  Download,
  ShieldCheck,
  Cpu,
} from 'lucide-react';

interface MaintenanceItem {
  id: string;
  subsystem: string;
  component: string;
  lastDate: string;
  technician: string;
  status: 'PASSED' | 'DUE_SOON' | 'NEEDS_INSPECTION';
  intervalNotes: string;
  details: string;
}

export const MaintenanceRecords: React.FC = () => {
  const [records, setRecords] = useState<MaintenanceItem[]>([
    {
      id: 'MAINT-01',
      subsystem: 'HULL_SEALS',
      component: 'Double Radial EPDM O-Rings (Electronics Bay Endcaps)',
      lastDate: '2026-10-28',
      technician: 'Lead Mech Tech A. Roy',
      status: 'PASSED',
      intervalNotes: 'Every 5 dives or 30 days',
      details: 'Cleaned with isopropyl alcohol, inspected under 10x loupe for grit/nicks, re-lubricated with Molykote 111 silicone grease.',
    },
    {
      id: 'MAINT-02',
      subsystem: 'POWER',
      component: '4S10P Samsung INR18650-35E Li-Ion Array',
      lastDate: '2026-10-29',
      technician: 'Systems Eng R. Patel',
      status: 'PASSED',
      intervalNotes: 'Every 10 cycles (Current: 14 cycles)',
      details: 'Capacity retention measured at 98.4% (496 Wh). BMS 4S individual cell balancing confirmed to within 0.02V.',
    },
    {
      id: 'MAINT-03',
      subsystem: 'PROPULSION',
      component: 'BlueRobotics T200 Brushless Thrusters (×2)',
      lastDate: '2026-10-27',
      technician: 'Lead Mech Tech A. Roy',
      status: 'PASSED',
      intervalNotes: 'Every 20 operating hours (Current: 16.4 hrs)',
      details: 'Rinsed with demineralized water. Ceramic bearings checked for axial play. Propeller blades free of cavitation pitting.',
    },
    {
      id: 'MAINT-04',
      subsystem: 'SENSORS',
      component: 'Keller 7LD / Bar30 Hydrostatic Pressure Sensor',
      lastDate: '2026-10-29',
      technician: 'Avionics Eng S. Majumder',
      status: 'PASSED',
      intervalNotes: 'Pre-mission zero tare',
      details: 'Atmospheric pressure reference zero tare calibrated to 101.3 kPa at sea level. Gel diaphragm inspected for bubbles.',
    },
    {
      id: 'MAINT-05',
      subsystem: 'GALVANIC',
      component: 'Sacrificial Zinc Hull Anodes (×2)',
      lastDate: '2026-10-25',
      technician: 'Lead Mech Tech A. Roy',
      status: 'DUE_SOON',
      intervalNotes: 'Inspect every 60 days',
      details: 'Mass loss evaluated at 15% (85% sacrificial mass remaining). Cleaned oxide layer with wire brush.',
    },
  ]);

  const [addNotice, setAddNotice] = useState<string | null>(null);

  const handleExportMaintenance = () => {
    const csvContent =
      'data:text/csv;charset=utf-8,' +
      'ID,Subsystem,Component,Last_Date,Technician,Status,Interval,Details\n' +
      records.map((r) => `"${r.id}","${r.subsystem}","${r.component}","${r.lastDate}","${r.technician}","${r.status}","${r.intervalNotes}","${r.details}"`).join('\n');
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', 'AUSS_Maintenance_Records.csv');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    setAddNotice('Exported maintenance history to CSV.');
    setTimeout(() => setAddNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Wrench className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              28 · SUBMERSIBLE PREVENTATIVE MAINTENANCE & SEALS LOG
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950 border border-emerald-500/80 text-emerald-300">
              ALL SEALS CERTIFIED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Hull O-ring maintenance, battery charge health, sacrificial anode tracking, and sensor calibration records
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleExportMaintenance}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>EXPORT CSV</span>
          </button>
        </div>
      </div>

      {addNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{addNotice}</span>
        </div>
      )}

      {/* Main Grid */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md space-y-3">
        <div className="flex justify-between items-center border-b border-naval-750 pb-2">
          <span className="font-bold text-white text-xs">CERTIFIED MAINTENANCE ACTIONS LOG</span>
          <span className="text-slate-400 text-[10px]">Naval Subsea Inspection Standard ISO-13628</span>
        </div>

        <div className="space-y-3">
          {records.map((r) => (
            <div
              key={r.id}
              className="p-3.5 rounded bg-naval-950 border border-naval-800 space-y-2 hover:border-cyan-500/50 transition-colors"
            >
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1 border-b border-naval-850 pb-1.5">
                <div className="flex items-center space-x-2">
                  <span className="font-bold text-cyan-tactical">{r.id}</span>
                  <span className="text-white font-bold">{r.component}</span>
                  <span className="px-1.5 py-0.2 rounded bg-naval-900 text-slate-400 text-[9px]">
                    {r.subsystem}
                  </span>
                </div>
                <div className="flex items-center space-x-2 text-[10px]">
                  <span className="text-slate-400">{r.lastDate}</span>
                  <span
                    className={`px-1.5 py-0.5 rounded font-bold ${
                      r.status === 'PASSED'
                        ? 'bg-emerald-950 text-emerald-300 border border-emerald-500'
                        : 'bg-amber-950 text-amber-300 border border-amber-500'
                    }`}
                  >
                    {r.status}
                  </span>
                </div>
              </div>

              <div className="text-[11px] font-sans text-slate-300 leading-relaxed">
                {r.details}
              </div>

              <div className="flex justify-between items-center text-[10px] text-slate-500 pt-1">
                <span>Inspected by: {r.technician}</span>
                <span>Interval: {r.intervalNotes}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

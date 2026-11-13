import React, { useState } from 'react';
import {
  PieChart,
  Download,
  Printer,
  CheckCircle2,
  FileText,
  ShieldCheck,
  AlertTriangle,
  Layers,
  Activity,
  Zap,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const PerformanceReports: React.FC = () => {
  const { navigation, power, timeline } = useTelemetry();

  const [printNotice, setPrintNotice] = useState<string | null>(null);

  const handlePrint = () => {
    window.print();
  };

  const handleExportText = () => {
    const reportText = `================================================================================
AUSS MISSION DEBRIEF & PERFORMANCE CERTIFICATION REPORT
Autonomous Underwater Surveillance Submarine · Naval Mission Control Center
Classification: UNCLASSIFIED / ACADEMIC ENGINEERING PROTOTYPE
Generated: 2026-10-30T12:59:34Z
================================================================================

1. EXECUTIVE MISSION SUMMARY
--------------------------------------------------------------------------------
Mission Identifier:       AUSS-SIM-001
Vehicle Designation:      AUSS-01 (Hull #1)
Operating Mode:           AUTONOMOUS
Primary Mission Objective: Harbour Basin Security Survey & Lawnmower FLS Sweep
Execution Status:         NOMINAL / SUCCESSFUL
Total Mission Duration:   01:52:00 (112 minutes planned)
Time to Contact:          T+01:06:10 (DET-NO-005 Diver)

2. NAVIGATION & HYDROGRAPHIC COVERAGE METRICS
--------------------------------------------------------------------------------
Total Distance Traveled:  2,420.5 metres
Bathymetric Area Mapped:  45,000 square metres (250m × 180m basin)
Maximum Depth Reached:    14.2 metres (Operating Envelope: 20.0m)
Mean Speed Over Ground:   0.71 m/s (1.38 knots)
DVL Bottom-Track Lock:    99.4% beam availability
Final Odometry Drift:     ±9.4 metres (EKF dead-reckoned uncertainty 1-sigma)

3. ELECTRICAL ENERGY & PROPULSION EFFICIENCY
--------------------------------------------------------------------------------
Battery Pack Nominal:     4S10P Samsung INR18650-35E Li-Ion (504 Wh)
Starting State of Charge: 100.0%
Ending State of Charge:   77.3%
Total Energy Consumed:    114.4 Wh
Energy Efficiency:        47.3 Wh per kilometre
Mean Power Consumption:   63.8 Watts (Propulsion 38W, Jetson 15W, Sonar 8.5W, Avionics 4.3W)
Failsafe Reserve Margin:  Safe (> 20.0% reserve threshold)

4. PAYLOAD SURVEILLANCE & AI THREAT CLASSIFICATION
--------------------------------------------------------------------------------
Total Acoustic Contacts:  5 contacts logged
Validated Threats:        1 high-priority contact (DET-NO-005 Diver, conf 0.82)
False Alarm Filter:       2 contacts dismissed (submerged debris, bio-clutter)
Reclassified Hazards:     2 contacts (anchor chain, concrete mooring block)
Acoustic Modem Uplinks:   134 64-bit frames received (SNR +14.8 dB, BER < 10^-4)

5. POST-MISSION MAINTENANCE ACTIONS REQUIRED
--------------------------------------------------------------------------------
[ ] Inspect double O-ring radial hull seals for particulate contamination (§3.5)
[ ] Connect wireless inductive dock / CC-CV charger to restore 4S10P pack to 16.8V
[ ] Download raw H.265 optical footage from Samsung 980 NVMe SSD
[ ] Flush thruster propeller housings with fresh demineralized water
================================================================================`;

    const blob = new Blob([reportText], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'AUSS_Mission_Debrief_Report_001.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    setPrintNotice('Mission debrief report downloaded to file.');
    setTimeout(() => setPrintNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <PieChart className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              22 · AUTOMATED MISSION PERFORMANCE & DEBRIEF REPORTS
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-emerald-950 border border-emerald-500/80 text-emerald-300">
              REPORT READY FOR CERTIFICATION
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Mission AUSS-SIM-001 debrief document · Hydrographic coverage, energy balance, and AI classification review
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handlePrint}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Printer className="w-3.5 h-3.5" />
            <span>PRINT REPORT</span>
          </button>

          <button
            onClick={handleExportText}
            className="px-3 py-1.5 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-1.5 transition-colors shadow-tactical-cyan"
          >
            <Download className="w-3.5 h-3.5" />
            <span>DOWNLOAD REPORT (.TXT)</span>
          </button>
        </div>
      </div>

      {printNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{printNotice}</span>
        </div>
      )}

      {/* Styled Printable Report Card */}
      <div className="bg-naval-900 border border-naval-700/80 rounded-lg p-6 font-mono text-xs shadow-xl space-y-6 max-w-4xl mx-auto">
        {/* Document Header */}
        <div className="border-b-2 border-cyan-500 pb-4 flex justify-between items-start">
          <div>
            <div className="text-[10px] text-cyan-tactical tracking-widest uppercase font-bold">
              Autonomous Underwater Surveillance Submarine · Naval Control Station
            </div>
            <h1 className="text-lg font-bold text-white mt-1">
              MISSION DEBRIEF & PERFORMANCE CERTIFICATION REPORT
            </h1>
            <div className="text-slate-400 text-[11px] mt-0.5">
              Mission ID: <strong className="text-white">AUSS-SIM-001</strong> · Hull ID: <strong className="text-white">AUSS-01</strong> · Date: 2026-10-30
            </div>
          </div>
          <span className="px-2.5 py-1 rounded bg-naval-950 border border-naval-700 text-[10px] font-bold text-slate-300">
            UNCLASSIFIED / PROTOTYPE
          </span>
        </div>

        {/* Section 1 */}
        <div className="space-y-2">
          <h3 className="text-xs font-bold text-cyan-tactical border-b border-naval-800 pb-1">
            1. EXECUTIVE OPERATIONAL SUMMARY
          </h3>
          <p className="font-sans text-xs text-slate-300 leading-relaxed">
            The Autonomous Underwater Surveillance Submarine (AUSS-01) executed a 112-minute autonomous lawnmower acoustic sweep of the designated 250m × 180m harbour basin at an average depth of 14.0 metres. All navigation and propulsion subsystems functioned within nominal tolerances. A high-priority diver anomaly (DET-NO-005) was detected at T+01:06:10 by the forward-looking sonar and confirmed by optical camera strobe.
          </p>
        </div>

        {/* Section 2 */}
        <div className="space-y-2">
          <h3 className="text-xs font-bold text-cyan-tactical border-b border-naval-800 pb-1">
            2. HYDROGRAPHIC COVERAGE & NAVIGATION METRICS
          </h3>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-1">
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">TOTAL DISTANCE</div>
              <div className="text-sm font-bold text-white mt-0.5">2,420.5 m</div>
            </div>
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">MAPPED AREA</div>
              <div className="text-sm font-bold text-cyan-tactical mt-0.5">45,000 m²</div>
            </div>
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">MAX DEPTH</div>
              <div className="text-sm font-bold text-white mt-0.5">14.2 m</div>
            </div>
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">FINAL 1σ DRIFT</div>
              <div className="text-sm font-bold text-amber-400 mt-0.5">±9.4 m</div>
            </div>
          </div>
        </div>

        {/* Section 3 */}
        <div className="space-y-2">
          <h3 className="text-xs font-bold text-cyan-tactical border-b border-naval-800 pb-1">
            3. ENERGY BALANCE & POWER PROFILE
          </h3>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-1">
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">STARTING SOC</div>
              <div className="text-sm font-bold text-white mt-0.5">100.0%</div>
            </div>
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">ENDING SOC</div>
              <div className="text-sm font-bold text-emerald-400 mt-0.5">77.3%</div>
            </div>
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">ENERGY USED</div>
              <div className="text-sm font-bold text-purple-300 mt-0.5">114.4 Wh</div>
            </div>
            <div className="bg-naval-950 p-2.5 rounded border border-naval-800">
              <div className="text-slate-500 text-[10px]">EFFICIENCY</div>
              <div className="text-sm font-bold text-white mt-0.5">47.3 Wh/km</div>
            </div>
          </div>
        </div>

        {/* Section 4 */}
        <div className="space-y-2">
          <h3 className="text-xs font-bold text-cyan-tactical border-b border-naval-800 pb-1">
            4. POST-MISSION MAINTENANCE PROTOCOL
          </h3>
          <ul className="list-disc pl-5 space-y-1 text-[11px] font-sans text-slate-300">
            <li>Inspect double O-ring radial hull seals for salt or grit contamination (§3.5).</li>
            <li>Connect CC-CV battery charger to restore 4S10P pack to 16.8V terminal voltage.</li>
            <li>Archive raw NVMe optical video and sonar recordings to shore database.</li>
            <li>Rinse propulsion thrusters with fresh demineralized water.</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

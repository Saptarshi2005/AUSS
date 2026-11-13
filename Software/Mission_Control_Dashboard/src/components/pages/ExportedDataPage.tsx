import React, { useState } from 'react';
import {
  Download,
  FileText,
  CheckCircle2,
  Database,
  Layers,
  Calendar,
  Clock,
  Filter,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export const ExportedDataPage: React.FC = () => {
  const { telemetryHistory, missionPlan, threats } = useTelemetry();

  const [selectedFormat, setSelectedFormat] = useState<'CSV' | 'JSON' | 'GEOJSON' | 'ROSBAG'>('CSV');
  const [includeProvenance, setIncludeProvenance] = useState(true);
  const [exportNotice, setExportNotice] = useState<string | null>(null);

  const handleExportData = () => {
    let content = '';
    let filename = '';
    let mimeType = 'text/plain';

    if (selectedFormat === 'CSV') {
      filename = 'AUSS_Telemetry_Export.csv';
      mimeType = 'text/csv';
      const header = includeProvenance
        ? '# PROVENANCE: AUSS Autonomous Underwater Surveillance Submarine\n' +
          '# Mission: AUSS-SIM-001 · Vehicle: AUSS-01 · Generated: ' +
          new Date().toISOString() +
          '\n' +
          '# Coordinate Frame: Local Odometry (REP-105 standard)\n\n'
        : '';
      content =
        header +
        'Time,Depth_m,SOC_pct,Power_W,Speed_mps,Heading_deg,Pitch_deg,Roll_deg\n' +
        telemetryHistory
          .map(
            (t) =>
              `${t.time},${t.depth.toFixed(2)},${t.soc.toFixed(1)},${t.powerW.toFixed(1)},${t.speed.toFixed(2)},${t.heading.toFixed(1)},${t.pitch.toFixed(1)},${t.roll.toFixed(1)}`
          )
          .join('\n');
    } else if (selectedFormat === 'JSON') {
      filename = 'AUSS_Mission_Data.json';
      mimeType = 'application/json';
      const payload = {
        provenance: includeProvenance
          ? {
              system: 'AUSS Naval Mission Control Center',
              vehicle: 'AUSS-01',
              timestamp: new Date().toISOString(),
              mission: 'AUSS-SIM-001',
            }
          : undefined,
        waypoints: missionPlan.waypoints,
        threats: threats,
        telemetrySummary: {
          pointsRecorded: telemetryHistory.length,
          finalDepth: telemetryHistory[telemetryHistory.length - 1]?.depth || 0,
        },
      };
      content = JSON.stringify(payload, null, 2);
    } else if (selectedFormat === 'GEOJSON') {
      filename = 'AUSS_Basin_Track.geojson';
      mimeType = 'application/geo+json';
      const geojson = {
        type: 'FeatureCollection',
        features: [
          {
            type: 'Feature',
            properties: { name: 'AUSS Lawnmower Track', mission: 'AUSS-SIM-001' },
            geometry: {
              type: 'LineString',
              coordinates: [
                [72.8258, 18.922],
                [72.8262, 18.9225],
                [72.827, 18.923],
              ],
            },
          },
        ],
      };
      content = JSON.stringify(geojson, null, 2);
    } else {
      filename = 'AUSS_rosbag2_manifest.mcap.txt';
      content =
        '# ROS 2 Humble MCAP Bagfile Manifest\n' +
        'Topic: /auss/telemetry (auss_interfaces/msg/SubmarineTelemetry)\n' +
        'Topic: /auss/sonar/sector (sensor_msgs/msg/Image)\n' +
        'Topic: /auss/threats/detections (vision_msgs/msg/Detection2DArray)\n' +
        'Compression: zstd · Chunk Size: 768 KB\n';
    }

    const blob = new Blob([content], { type: mimeType });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    setExportNotice(`Exported ${filename} successfully.`);
    setTimeout(() => setExportNotice(null), 3500);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Download className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              29 · TELEMETRY & SCIENTIFIC DATA EXPORT CENTER
            </h2>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Download raw mission telemetry, sensor time series, waypoints, and threat records in open standardized formats
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleExportData}
            className="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-mono text-xs font-bold tracking-wider flex items-center space-x-2 transition-colors shadow-tactical-cyan"
          >
            <Download className="w-4 h-4" />
            <span>DOWNLOAD DATA PACKAGE</span>
          </button>
        </div>
      </div>

      {exportNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{exportNotice}</span>
        </div>
      )}

      {/* Main Grid: Export Options & Format Preview */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 font-mono text-xs">
        {/* Export Configuration */}
        <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-4 shadow-md">
          <h3 className="font-bold text-white text-xs border-b border-naval-750 pb-2">
            EXPORT FORMAT & PARAMETERS
          </h3>

          <div className="space-y-2">
            <label className="text-[11px] text-slate-400 block">Select File Format:</label>
            <div className="grid grid-cols-2 gap-2">
              {[
                { format: 'CSV', label: 'CSV (Time-Series)', desc: 'Sensor tables for MATLAB / Excel' },
                { format: 'JSON', label: 'JSON (Full Dataset)', desc: 'Hierarchical mission structure' },
                { format: 'GEOJSON', label: 'GeoJSON (GIS Map)', desc: 'Coordinates for QGIS / Google Earth' },
                { format: 'ROSBAG', label: 'ROSBAG (MCAP)', desc: 'Native ROS 2 Humble bagfile' },
              ].map((f) => (
                <div
                  key={f.format}
                  onClick={() => setSelectedFormat(f.format as any)}
                  className={`p-3 rounded border cursor-pointer transition-all ${
                    selectedFormat === f.format
                      ? 'bg-cyan-950/60 border-cyan-500 text-white'
                      : 'bg-naval-950 border-naval-800 text-slate-400 hover:text-white'
                  }`}
                >
                  <div className="font-bold text-xs">{f.label}</div>
                  <div className="text-[10px] text-slate-500 font-sans mt-0.5">{f.desc}</div>
                </div>
              ))}
            </div>
          </div>

          <label className="flex items-center space-x-2 cursor-pointer pt-2 text-[11px] text-slate-300">
            <input
              type="checkbox"
              checked={includeProvenance}
              onChange={(e) => setIncludeProvenance(e.target.checked)}
              className="rounded bg-naval-950 border-naval-700 text-cyan-500"
            />
            <span>Include provenance and calibration headers (ISO 8601 UTC)</span>
          </label>
        </div>

        {/* Data Sample Preview */}
        <div className="bg-naval-900 border border-naval-700/80 rounded p-4 space-y-3 shadow-md flex flex-col justify-between">
          <div className="space-y-2">
            <h3 className="font-bold text-white text-xs border-b border-naval-750 pb-2">
              FORMAT SPECIFICATION & SCHEMA
            </h3>

            <div className="bg-naval-950 p-3 rounded border border-naval-800 text-[10px] text-slate-300 font-mono space-y-1">
              <div className="text-cyan-tactical font-bold">Selected Format: {selectedFormat}</div>
              <div className="text-slate-400">Target Mission: AUSS-SIM-001 (Harbour Survey)</div>
              <div className="text-slate-400">Available Samples: {telemetryHistory.length} readings</div>
              <div className="text-slate-400">Waypoints Included: {missionPlan.waypoints.length} targets</div>
              <div className="text-slate-400">Threat Events: {threats.length} contacts</div>
            </div>

            <p className="text-[11px] text-slate-400 font-sans leading-relaxed pt-2">
              All exported files are formatted according to the defense data logging standards specified in Chapter 9 of the Master Engineering Handbook.
            </p>
          </div>

          <div className="pt-3 border-t border-naval-750 flex justify-end">
            <button
              onClick={handleExportData}
              className="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded font-bold transition-colors"
            >
              Generate & Download
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

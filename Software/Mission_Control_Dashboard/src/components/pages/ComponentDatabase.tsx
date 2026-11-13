import React, { useState } from 'react';
import {
  Cpu,
  Search,
  Download,
  Filter,
  CheckCircle2,
  AlertTriangle,
  Zap,
  Layers,
} from 'lucide-react';
import { MASTER_BOM_DATA } from '../../data/bomData';
import { HardwareComponentItem } from '../../types/hardware';

export const ComponentDatabase: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [subsystemFilter, setSubsystemFilter] = useState('ALL');
  const [exportNotice, setExportNotice] = useState<string | null>(null);

  const subsystems = [
    'ALL',
    'COMPUTING',
    'POWER',
    'PROPULSION',
    'NAVIGATION_SENSORS',
    'SONAR_SURVEILLANCE',
    'COMMUNICATION',
    'MECHANICAL_HULL',
  ];

  const handleExportCsv = () => {
    const csvContent =
      'data:text/csv;charset=utf-8,' +
      'BOM_ID,Subsystem,Component_Name,Manufacturer,Model,Supply_Voltage,Power_W,Integration_Status,Handbook_Ref\n' +
      MASTER_BOM_DATA.map(
        (b) =>
          `"${b.id}","${b.subsystem}","${b.componentName}","${b.manufacturerOrVendor}","${b.model}","${b.supplyVoltage}","${b.powerDrawWatts}","${b.integrationStatus}","${b.handbookReference}"`
      ).join('\n');

    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', 'AUSS_Master_BOM_Component_Database.csv');
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);

    setExportNotice('Exported component database to CSV.');
    setTimeout(() => setExportNotice(null), 3000);
  };

  const filtered = MASTER_BOM_DATA.filter((c) => {
    const matchesSub = subsystemFilter === 'ALL' || c.subsystem === subsystemFilter;
    const matchesSearch =
      c.componentName.toLowerCase().includes(searchTerm.toLowerCase()) ||
      c.id.toLowerCase().includes(searchTerm.toLowerCase()) ||
      c.manufacturerOrVendor.toLowerCase().includes(searchTerm.toLowerCase()) ||
      c.model.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesSub && matchesSearch;
  });

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Cpu className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              25 · HARDWARE COMPONENT DATABASE & BILL OF MATERIALS (BOM)
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-naval-800 text-slate-300">
              {filtered.length} COMPONENTS INDEXED
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Verified hardware roster extracted from AUSS Master Engineering Handbook & AUSS_HARDWARE_BOM.xlsx
          </p>
        </div>

        <div className="flex items-center space-x-2">
          <button
            onClick={handleExportCsv}
            className="px-3 py-1.5 bg-naval-800 hover:bg-naval-750 border border-naval-700 text-slate-200 rounded font-mono text-xs flex items-center space-x-1.5 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>EXPORT BOM CSV</span>
          </button>
        </div>
      </div>

      {exportNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{exportNotice}</span>
        </div>
      )}

      {/* Filter and Search Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3 font-mono text-xs">
        <div className="flex items-center space-x-2">
          <Search className="w-4 h-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search by component name, model, manufacturer..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="bg-naval-950 border border-naval-700 rounded px-2.5 py-1 text-xs text-white focus:outline-none focus:border-cyan-500 w-80"
          />
        </div>

        <div className="flex items-center space-x-1">
          <span className="text-slate-400 text-[10px] mr-1">SUBSYSTEM:</span>
          {subsystems.map((sub) => (
            <button
              key={sub}
              onClick={() => setSubsystemFilter(sub)}
              className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                subsystemFilter === sub ? 'bg-cyan-600 text-white' : 'bg-naval-950 text-slate-400 hover:text-white'
              }`}
            >
              {sub.replace('_', ' ')}
            </button>
          ))}
        </div>
      </div>

      {/* Main Inventory Table */}
      <div className="bg-naval-900 border border-naval-700/80 rounded p-4 font-mono text-xs shadow-md">
        <div className="overflow-x-auto max-h-[550px] overflow-y-auto">
          <table className="w-full text-left text-[11px]">
            <thead className="sticky top-0 bg-naval-950 text-slate-400 text-[10px] border-b border-naval-800">
              <tr>
                <th className="py-2 px-2">BOM ID</th>
                <th className="py-2 px-2">SUBSYSTEM</th>
                <th className="py-2 px-2">COMPONENT NAME</th>
                <th className="py-2 px-2">MANUFACTURER / MODEL</th>
                <th className="py-2 px-2">SUPPLY VOLTAGE</th>
                <th className="py-2 px-2">POWER</th>
                <th className="py-2 px-2">STATUS</th>
                <th className="py-2 px-2">HANDBOOK REF</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-naval-800">
              {filtered.map((item) => (
                <tr key={item.id} className="hover:bg-naval-850/60 transition-colors">
                  <td className="py-2.5 px-2 font-bold text-cyan-tactical">{item.id}</td>
                  <td className="py-2.5 px-2 text-slate-400 text-[10px]">{item.subsystem}</td>
                  <td className="py-2.5 px-2 text-white font-sans text-xs font-semibold">{item.componentName}</td>
                  <td className="py-2.5 px-2 text-slate-300">
                    <div>{item.manufacturerOrVendor}</div>
                    <div className="text-[10px] text-slate-500">{item.model}</div>
                  </td>
                  <td className="py-2.5 px-2 text-cyan-tactical">{item.supplyVoltage}</td>
                  <td className="py-2.5 px-2 text-purple-300">{item.powerDrawWatts}</td>
                  <td className="py-2.5 px-2">
                    <span
                      className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                        item.integrationStatus === 'VERIFIED_MVP'
                          ? 'bg-emerald-950 text-emerald-300 border border-emerald-500'
                          : item.integrationStatus === 'RECOMMENDED_TIER'
                          ? 'bg-cyan-950 text-cyan-300 border border-cyan-500'
                          : 'bg-purple-950 text-purple-300 border border-purple-500'
                      }`}
                    >
                      {item.integrationStatus.replace('_', ' ')}
                    </span>
                  </td>
                  <td className="py-2.5 px-2 text-slate-400 text-[10px]">{item.handbookReference}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

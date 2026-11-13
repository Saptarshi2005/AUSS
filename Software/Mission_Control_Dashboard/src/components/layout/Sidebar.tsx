import React, { useState } from 'react';
import {
  // A. Operations
  LayoutDashboard,
  Navigation,
  Route,
  Clock,
  MapPin,
  
  // B. Surveillance
  Camera,
  Flame,
  Scan,
  Target,
  Crosshair,
  Video,
  
  // C. Vehicle
  BatteryCharging,
  Zap,
  Anchor,
  Activity,
  Compass,
  Radio,
  
  // D. Data & Analytics
  BarChart3,
  TrendingUp,
  History,
  FileText,
  PieChart,
  
  // E. Records & Documentation
  BookOpen,
  Workflow,
  Cpu,
  BookMarked,
  FileSpreadsheet,
  Wrench,
  Download,
  
  // F. System Management
  Users,
  Settings,
  Sliders,
  AlertOctagon,
  Database,
  RefreshCw,
  ShieldCheck,
  
  // UI icons
  ChevronDown,
  ChevronRight,
  ChevronLeft,
  Menu,
} from 'lucide-react';
import { useTelemetry } from '../../context/TelemetryContext';

export type PageId =
  // A. OPERATIONS
  | 'overview'
  | 'map'
  | 'planner'
  | 'timeline'
  | 'waypoints'
  // B. SURVEILLANCE
  | 'cameras'
  | 'thermal'
  | 'sonar'
  | 'threats'
  | 'contacts'
  | 'recordings'
  // C. VEHICLE
  | 'power'
  | 'propulsion'
  | 'ballast'
  | 'sensors'
  | 'nav_telemetry'
  | 'comms'
  // D. DATA & ANALYTICS
  | 'telemetry_live'
  | 'analytics'
  | 'replay'
  | 'logging'
  | 'reports'
  // E. RECORDS & DOCUMENTATION
  | 'documents'
  | 'circuits'
  | 'components'
  | 'handbook'
  | 'mission_reports'
  | 'maintenance'
  | 'exports'
  // F. SYSTEM MANAGEMENT
  | 'operators'
  | 'settings'
  | 'hardware'
  | 'thresholds'
  | 'database'
  | 'backup'
  | 'diagnostics';

interface SidebarProps {
  activePage: PageId;
  onSelectPage: (page: PageId) => void;
  collapsed: boolean;
  onToggleCollapse: () => void;
}

interface NavItem {
  id: PageId;
  label: string;
  icon: React.ElementType;
  badge?: string | number;
  badgeColor?: string;
  number: number;
}

interface NavSection {
  title: string;
  items: NavItem[];
}

export const Sidebar: React.FC<SidebarProps> = ({
  activePage,
  onSelectPage,
  collapsed,
  onToggleCollapse,
}) => {
  const { events, threats } = useTelemetry();

  const unackAlerts = events.filter((e) => !e.acknowledged && (e.severity === 'CRITICAL' || e.severity === 'WARNING')).length;
  const unverifiedThreats = threats.filter((t) => t.reviewStatus === 'UNVERIFIED').length;

  const [expandedSections, setExpandedSections] = useState<Record<string, boolean>>({
    OPERATIONS: true,
    SURVEILLANCE: true,
    VEHICLE: true,
    'DATA & ANALYTICS': true,
    'RECORDS & DOCUMENTATION': true,
    'SYSTEM MANAGEMENT': true,
  });

  const toggleSection = (sectionTitle: string) => {
    setExpandedSections((prev) => ({
      ...prev,
      [sectionTitle]: !prev[sectionTitle],
    }));
  };

  const sections: NavSection[] = [
    {
      title: 'OPERATIONS',
      items: [
        { id: 'overview', label: 'Mission Overview', icon: LayoutDashboard, number: 1 },
        { id: 'map', label: 'Navigation & Live Map', icon: Navigation, number: 2 },
        { id: 'planner', label: 'Mission Planning', icon: Route, number: 3 },
        { id: 'timeline', label: 'Mission Timeline', icon: Clock, number: 4 },
        { id: 'waypoints', label: 'Waypoint Management', icon: MapPin, number: 5 },
      ],
    },
    {
      title: 'SURVEILLANCE',
      items: [
        { id: 'cameras', label: 'Camera Surveillance', icon: Camera, number: 6 },
        { id: 'thermal', label: 'Thermal Imaging', icon: Flame, badge: 'PROPOSED', badgeColor: 'bg-purple-900/60 text-purple-300 border border-purple-500/40', number: 7 },
        { id: 'sonar', label: 'Sonar & Mapping', icon: Scan, number: 8 },
        { id: 'threats', label: 'AI Threat Detection', icon: Target, badge: unverifiedThreats > 0 ? `${unverifiedThreats} UNVERIFIED` : undefined, badgeColor: 'bg-red-500/80 text-white', number: 9 },
        { id: 'contacts', label: 'Contact Tracking', icon: Crosshair, number: 10 },
        { id: 'recordings', label: 'Surveillance Recordings', icon: Video, number: 11 },
      ],
    },
    {
      title: 'VEHICLE',
      items: [
        { id: 'power', label: 'Battery & Power', icon: BatteryCharging, number: 12 },
        { id: 'propulsion', label: 'Propulsion & Motor Health', icon: Zap, number: 13 },
        { id: 'ballast', label: 'Vehicle & Ballast Health', icon: Anchor, number: 14 },
        { id: 'sensors', label: 'Sensor Monitoring', icon: Activity, number: 15 },
        { id: 'nav_telemetry', label: 'Navigation Telemetry', icon: Compass, number: 16 },
        { id: 'comms', label: 'Communications', icon: Radio, number: 17 },
      ],
    },
    {
      title: 'DATA & ANALYTICS',
      items: [
        { id: 'telemetry_live', label: 'Real-Time Telemetry', icon: BarChart3, number: 18 },
        { id: 'analytics', label: 'Historical Analytics', icon: TrendingUp, number: 19 },
        { id: 'replay', label: 'Mission Replay', icon: History, number: 20 },
        { id: 'logging', label: 'Data Logging', icon: FileText, number: 21 },
        { id: 'reports', label: 'Performance Reports', icon: PieChart, number: 22 },
      ],
    },
    {
      title: 'RECORDS & DOCUMENTATION',
      items: [
        { id: 'documents', label: 'Engineering Documents', icon: BookOpen, number: 23 },
        { id: 'circuits', label: 'Circuit Diagrams', icon: Workflow, number: 24 },
        { id: 'components', label: 'Component Database', icon: Cpu, number: 25 },
        { id: 'handbook', label: 'Technical Handbook', icon: BookMarked, number: 26 },
        { id: 'mission_reports', label: 'Mission Reports', icon: FileSpreadsheet, number: 27 },
        { id: 'maintenance', label: 'Maintenance Records', icon: Wrench, number: 28 },
        { id: 'exports', label: 'Exported Data', icon: Download, number: 29 },
      ],
    },
    {
      title: 'SYSTEM MANAGEMENT',
      items: [
        { id: 'operators', label: 'Operator Management', icon: Users, number: 30 },
        { id: 'settings', label: 'System Configuration', icon: Settings, number: 31 },
        { id: 'hardware', label: 'Hardware Configuration', icon: Sliders, number: 32 },
        { id: 'thresholds', label: 'Alert Thresholds', icon: AlertOctagon, badge: unackAlerts > 0 ? unackAlerts : undefined, badgeColor: 'bg-amber-500 text-black', number: 33 },
        { id: 'database', label: 'Database Management', icon: Database, number: 34 },
        { id: 'backup', label: 'Backup & Restore', icon: RefreshCw, number: 35 },
        { id: 'diagnostics', label: 'System Diagnostics', icon: ShieldCheck, number: 36 },
      ],
    },
  ];

  return (
    <aside
      className={`h-full flex-shrink-0 bg-naval-950 border-r border-naval-700/80 flex flex-col justify-between transition-all duration-300 z-20 select-none ${
        collapsed ? 'w-16' : 'w-72'
      }`}
    >
      {/* Collapse Toggle Button at Top (Matching Screenshot) */}
      <div className="flex-shrink-0 p-2 border-b border-naval-800">
        <button
          onClick={onToggleCollapse}
          className="w-full flex items-center space-x-2 px-3 py-1.5 rounded bg-naval-900 hover:bg-naval-850 text-slate-300 hover:text-white border border-naval-750 text-xs font-mono transition-colors"
          title={collapsed ? "Expand Navigation" : "Collapse Navigation"}
        >
          <Menu className="w-4 h-4 text-cyan-tactical flex-shrink-0" />
          {!collapsed && <span className="font-semibold tracking-wider">Collapse</span>}
        </button>
      </div>

      {/* Nav Scroll Area - Scrolls independently without moving main dashboard */}
      <div className="flex-1 min-h-0 overflow-y-auto overflow-x-hidden p-2 space-y-3">
        {sections.map((section) => {
          const isExpanded = expandedSections[section.title] ?? true;
          return (
            <div key={section.title} className="space-y-0.5">
              {!collapsed && (
                <button
                  onClick={() => toggleSection(section.title)}
                  className="w-full flex items-center justify-between px-2.5 py-1 text-[10px] font-mono tracking-widest text-slate-400 font-bold uppercase hover:text-slate-200 transition-colors"
                >
                  <span>{section.title}</span>
                  {isExpanded ? <ChevronDown className="w-3 h-3 text-slate-400" /> : <ChevronRight className="w-3 h-3 text-slate-400" />}
                </button>
              )}

              {(isExpanded || collapsed) && (
                <div className="space-y-0.5">
                  {section.items.map((item) => {
                    const Icon = item.icon;
                    const isActive = activePage === item.id;
                    return (
                      <button
                        key={item.id}
                        onClick={() => onSelectPage(item.id)}
                        title={collapsed ? `${item.number}. ${item.label}` : undefined}
                        className={`w-full group flex items-center rounded px-2.5 py-1.5 text-xs font-sans transition-all relative ${
                          isActive
                            ? 'bg-naval-800 text-cyan-tactical border-l-2 border-cyan-tactical shadow-tactical-cyan font-semibold'
                            : 'text-slate-300 hover:bg-naval-900/80 hover:text-slate-100'
                        }`}
                      >
                        <div className="flex items-center space-x-2.5 min-w-0">
                          <Icon
                            className={`w-4 h-4 flex-shrink-0 transition-colors ${
                              isActive ? 'text-cyan-tactical' : 'text-slate-400 group-hover:text-cyan-300'
                            }`}
                          />
                          {!collapsed && (
                            <span className="truncate text-[12px] tracking-wide text-left flex-1">
                              {item.label}
                            </span>
                          )}
                        </div>

                        {!collapsed && (
                          <div className="ml-auto flex items-center space-x-1.5 flex-shrink-0">
                            {item.badge !== undefined && (
                              <span
                                className={`px-1.5 py-0.2 rounded text-[9px] font-mono font-bold leading-tight ${item.badgeColor}`}
                              >
                                {item.badge}
                              </span>
                            )}
                            <span className="text-[9px] font-mono text-slate-400">
                              {item.number}
                            </span>
                          </div>
                        )}

                        {collapsed && item.badge !== undefined && (
                          <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-amber-500 animate-pulse" />
                        )}
                      </button>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* Footer Info - Pinned at bottom */}
      <div className="flex-shrink-0 p-2 border-t border-naval-800 bg-naval-950/60 font-mono text-[9px] text-slate-400">
        {!collapsed && (
          <div className="space-y-0.5">
            <div className="flex justify-between">
              <span>VEHICLE:</span>
              <span className="text-cyan-400 font-bold">AUSS-01</span>
            </div>
            <div className="flex justify-between">
              <span>ACTIVE ARCH:</span>
              <span className="text-slate-300">4S10P Li-ion (14.4V)</span>
            </div>
            <div className="flex justify-between">
              <span>STACK:</span>
              <span className="text-emerald-400">ROS 2 Humble / FastAPI</span>
            </div>
          </div>
        )}
      </div>
    </aside>
  );
};

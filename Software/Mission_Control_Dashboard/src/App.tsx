import React, { useState, useEffect } from 'react';
import { AuthProvider } from './context/AuthContext';
import { TelemetryProvider } from './context/TelemetryContext';
import { Header } from './components/layout/Header';
import { Sidebar, PageId } from './components/layout/Sidebar';
import { AlertsDrawer } from './components/layout/AlertsDrawer';

// A. OPERATIONS
import { MissionOverview } from './components/pages/MissionOverview';
import { NavigationLiveMap } from './components/pages/NavigationLiveMap';
import { MissionPlanning } from './components/pages/MissionPlanning';
import { MissionTimeline } from './components/pages/MissionTimeline';
import { WaypointManagement } from './components/pages/WaypointManagement';

// B. SURVEILLANCE
import { CameraSurveillance } from './components/pages/CameraSurveillance';
import { ThermalImaging } from './components/pages/ThermalImaging';
import { SonarMapping } from './components/pages/SonarMapping';
import { ThreatDetectionPage } from './components/pages/ThreatDetectionPage';
import { ContactTracking } from './components/pages/ContactTracking';
import { SurveillanceRecordings } from './components/pages/SurveillanceRecordings';

// C. VEHICLE
import { BatteryPower } from './components/pages/BatteryPower';
import { PropulsionMotorHealth } from './components/pages/PropulsionMotorHealth';
import { VehicleBallastHealth } from './components/pages/VehicleBallastHealth';
import { SensorMonitoring } from './components/pages/SensorMonitoring';
import { NavigationTelemetryPage } from './components/pages/NavigationTelemetryPage';
import { CommunicationSystems } from './components/pages/CommunicationSystems';

// D. DATA & ANALYTICS
import { RealTimeTelemetry } from './components/pages/RealTimeTelemetry';
import { HistoricalAnalytics } from './components/pages/HistoricalAnalytics';
import { MissionReplayPage } from './components/pages/MissionReplayPage';
import { DataLogging } from './components/pages/DataLogging';
import { PerformanceReports } from './components/pages/PerformanceReports';

// E. RECORDS & DOCUMENTATION
import { EngineeringDocuments } from './components/pages/EngineeringDocuments';
import { CircuitDiagrams } from './components/pages/CircuitDiagrams';
import { ComponentDatabase } from './components/pages/ComponentDatabase';
import { TechnicalHandbookPage } from './components/pages/TechnicalHandbookPage';
import { MissionReports } from './components/pages/MissionReports';
import { MaintenanceRecords } from './components/pages/MaintenanceRecords';
import { ExportedDataPage } from './components/pages/ExportedDataPage';

// F. SYSTEM MANAGEMENT
import { OperatorManagement } from './components/pages/OperatorManagement';
import { SystemConfigurationPage } from './components/pages/SystemConfigurationPage';
import { HardwareConfiguration } from './components/pages/HardwareConfiguration';
import { AlertThresholdsPage } from './components/pages/AlertThresholdsPage';
import { DatabaseManagement } from './components/pages/DatabaseManagement';
import { BackupRestore } from './components/pages/BackupRestore';
import { SystemDiagnostics } from './components/pages/SystemDiagnostics';

const AppContent: React.FC = () => {
  const [activePage, setActivePage] = useState<PageId>('overview');
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [alertsDrawerOpen, setAlertsDrawerOpen] = useState(false);

  // Reset scroll position to top whenever user switches module page
  useEffect(() => {
    const viewport = document.getElementById('auss-main-viewport');
    if (viewport) {
      viewport.scrollTop = 0;
    }
  }, [activePage]);

  // Support keyboard navigation and scrolling: PageUp, PageDown, Home, End, Up/Down arrows
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      const activeEl = document.activeElement;
      if (activeEl && ['INPUT', 'TEXTAREA', 'SELECT'].includes(activeEl.tagName)) {
        return;
      }

      const viewport = document.getElementById('auss-main-viewport');
      if (!viewport) return;

      if (e.key === 'PageDown' || (e.key === ' ' && !e.shiftKey)) {
        e.preventDefault();
        viewport.scrollBy({ top: viewport.clientHeight * 0.8, behavior: 'smooth' });
      } else if (e.key === 'PageUp' || (e.key === ' ' && e.shiftKey)) {
        e.preventDefault();
        viewport.scrollBy({ top: -viewport.clientHeight * 0.8, behavior: 'smooth' });
      } else if (e.key === 'Home') {
        e.preventDefault();
        viewport.scrollTo({ top: 0, behavior: 'smooth' });
      } else if (e.key === 'End') {
        e.preventDefault();
        viewport.scrollTo({ top: viewport.scrollHeight, behavior: 'smooth' });
      } else if (e.key === 'ArrowDown') {
        e.preventDefault();
        viewport.scrollBy({ top: 90, behavior: 'smooth' });
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        viewport.scrollBy({ top: -90, behavior: 'smooth' });
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  const renderActivePage = () => {
    switch (activePage) {
      // A. OPERATIONS
      case 'overview':
        return <MissionOverview onNavigate={setActivePage} />;
      case 'map':
        return <NavigationLiveMap />;
      case 'planner':
        return <MissionPlanning />;
      case 'timeline':
        return <MissionTimeline />;
      case 'waypoints':
        return <WaypointManagement />;

      // B. SURVEILLANCE
      case 'cameras':
        return <CameraSurveillance />;
      case 'thermal':
        return <ThermalImaging />;
      case 'sonar':
        return <SonarMapping />;
      case 'threats':
        return <ThreatDetectionPage />;
      case 'contacts':
        return <ContactTracking />;
      case 'recordings':
        return <SurveillanceRecordings />;

      // C. VEHICLE
      case 'power':
        return <BatteryPower />;
      case 'propulsion':
        return <PropulsionMotorHealth />;
      case 'ballast':
        return <VehicleBallastHealth />;
      case 'sensors':
        return <SensorMonitoring />;
      case 'nav_telemetry':
        return <NavigationTelemetryPage />;
      case 'comms':
        return <CommunicationSystems />;

      // D. DATA & ANALYTICS
      case 'telemetry_live':
        return <RealTimeTelemetry />;
      case 'analytics':
        return <HistoricalAnalytics />;
      case 'replay':
        return <MissionReplayPage />;
      case 'logging':
        return <DataLogging />;
      case 'reports':
        return <PerformanceReports />;

      // E. RECORDS & DOCUMENTATION
      case 'documents':
        return <EngineeringDocuments />;
      case 'circuits':
        return <CircuitDiagrams />;
      case 'components':
        return <ComponentDatabase />;
      case 'handbook':
        return <TechnicalHandbookPage />;
      case 'mission_reports':
        return <MissionReports />;
      case 'maintenance':
        return <MaintenanceRecords />;
      case 'exports':
        return <ExportedDataPage />;

      // F. SYSTEM MANAGEMENT
      case 'operators':
        return <OperatorManagement />;
      case 'settings':
        return <SystemConfigurationPage />;
      case 'hardware':
        return <HardwareConfiguration />;
      case 'thresholds':
        return <AlertThresholdsPage />;
      case 'database':
        return <DatabaseManagement />;
      case 'backup':
        return <BackupRestore />;
      case 'diagnostics':
        return <SystemDiagnostics />;

      default:
        return <MissionOverview onNavigate={setActivePage} />;
    }
  };

  return (
    <div className="h-screen w-screen bg-naval-950 text-slate-100 flex flex-col font-sans select-none overflow-hidden">
      {/* Top Fixed Command Header - Always pinned at top, never covered, never scrolls away */}
      <div className="flex-shrink-0 z-30 shadow-xl">
        <Header onToggleAlertsDrawer={() => setAlertsDrawerOpen((prev) => !prev)} />
      </div>

      {/* Main Layout Area: Independent Sidebar + Independent Scrollable Viewport */}
      <div className="flex-1 min-h-0 w-full flex overflow-hidden relative">
        <Sidebar
          activePage={activePage}
          onSelectPage={setActivePage}
          collapsed={sidebarCollapsed}
          onToggleCollapse={() => setSidebarCollapsed((prev) => !prev)}
        />

        {/* Main Content Area - Fully scrollable with mouse wheel, trackpad, and keyboard */}
        <main
          id="auss-main-viewport"
          tabIndex={0}
          className="flex-1 min-h-0 min-w-0 overflow-y-auto overflow-x-hidden bg-naval-950/80 naval-grid relative focus:outline-none scroll-smooth"
        >
          <div className="p-3 lg:p-5 max-w-[1920px] mx-auto pb-24">
            {renderActivePage()}
          </div>
        </main>
      </div>

      {/* Slide-out Tactical Alerts Drawer */}
      <AlertsDrawer
        isOpen={alertsDrawerOpen}
        onClose={() => setAlertsDrawerOpen(false)}
      />
    </div>
  );
};

export const App: React.FC = () => {
  return (
    <AuthProvider>
      <TelemetryProvider>
        <AppContent />
      </TelemetryProvider>
    </AuthProvider>
  );
};

export default App;

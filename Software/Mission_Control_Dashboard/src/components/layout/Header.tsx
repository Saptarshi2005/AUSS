import React, { useState, useEffect } from 'react';
import { 
  Bell, 
  Volume2, 
  VolumeX, 
  User, 
  Play, 
  Pause, 
  RotateCcw, 
  CheckCircle2, 
  AlertTriangle,
  ChevronDown,
  Layers,
  Radio,
  Server,
  Zap,
} from 'lucide-react';
import { useTelemetry, SCENARIOS } from '../../context/TelemetryContext';
import { useAuth, OperatorRole } from '../../context/AuthContext';

interface HeaderProps {
  onToggleAlertsDrawer: () => void;
}

export const Header: React.FC<HeaderProps> = ({ onToggleAlertsDrawer }) => {
  const { 
    operatingMode, 
    setOperatingMode, 
    connectionState, 
    vehicleOperatingMode, 
    failsafeState,
    backendConnected,
    backendType,
    events, 
    audioMuted, 
    setAudioMuted,
    activeScenarioId,
    setScenario,
    isPaused,
    pauseSimulation,
    resumeSimulation,
    restartSimulation,
    simulationSpeed,
    setSimulationSpeed,
    currentTimeS,
    setSimulationTime,
    totalDurationS,
  } = useTelemetry();

  const { currentOperator, setOperatorRole } = useAuth();
  const [operatorDropdownOpen, setOperatorDropdownOpen] = useState(false);
  const [modeConfirmModalOpen, setModeConfirmModalOpen] = useState(false);

  // Time clocks for UTC and Local (IST)
  const [utcTime, setUtcTime] = useState<string>('');
  const [istTime, setIstTime] = useState<string>('');

  useEffect(() => {
    const updateTime = () => {
      const now = new Date();
      // Format: 12:59:45Z
      const utcHours = String(now.getUTCHours()).padStart(2, '0');
      const utcMins = String(now.getUTCMinutes()).padStart(2, '0');
      const utcSecs = String(now.getUTCSeconds()).padStart(2, '0');
      setUtcTime(`${utcHours}:${utcMins}:${utcSecs}Z`);

      // Format Local (IST): 18:29:45 IST
      const istString = now.toLocaleTimeString('en-US', {
        timeZone: 'Asia/Kolkata',
        hour12: false,
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
      });
      setIstTime(`${istString} IST`);
    };

    updateTime();
    const timer = setInterval(updateTime, 1000);
    return () => clearInterval(timer);
  }, []);

  const activeAlerts = events.filter((e) => e.severity === 'CRITICAL' || e.severity === 'WARNING');
  const unackAlertsCount = activeAlerts.filter((e) => !e.acknowledged).length;

  const currentScenario = SCENARIOS.find((s) => s.id === activeScenarioId) || SCENARIOS[0];

  // Helper formatting for T+01:05:30
  const formatTime = (secs: number) => {
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    const s = Math.floor(secs % 60);
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  };

  const handleRoleSelect = (role: OperatorRole) => {
    setOperatorRole(role);
    setOperatorDropdownOpen(false);
  };

  const toggleOperatingMode = () => {
    if (operatingMode === 'SIMULATION') {
      setModeConfirmModalOpen(true);
    } else {
      setOperatingMode('SIMULATION');
    }
  };

  const confirmSwitchToLive = () => {
    setOperatingMode('LIVE_HARDWARE');
    setModeConfirmModalOpen(false);
  };

  return (
    <>
      <header className="bg-naval-950 border-b border-naval-700/80 text-slate-200 z-30 select-none shadow-xl">
        {/* ROW 1: PRIMARY COMMAND HEADER */}
        <div className="h-14 px-4 flex items-center justify-between border-b border-naval-800/80">
          {/* Left: Naval Submarine Logo & Subtitle */}
          <div className="flex items-center space-x-3 min-w-0">
            {/* Circular Submarine Periscope Logo */}
            <div className="relative flex items-center justify-center w-9 h-9 rounded-full bg-naval-900 border-2 border-cyan-400/60 shadow-[0_0_12px_rgba(0,240,255,0.3)] flex-shrink-0">
              <svg className="w-5 h-5 text-cyan-tactical" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <path d="m2 12 3-3h14l3 3-3 3H5l-3-3z"/>
                <path d="M8 9V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v3"/>
                <circle cx="12" cy="12" r="2"/>
              </svg>
              <div className="absolute -bottom-0.5 -right-0.5 w-2.5 h-2.5 rounded-full bg-emerald-400 border border-naval-950 animate-pulse" />
            </div>

            <div className="min-w-0">
              <div className="flex items-center space-x-2">
                <h1 className="font-mono font-bold tracking-wider text-sm lg:text-base text-white truncate">
                  AUSS MISSION CONTROL CENTER
                </h1>
              </div>
              <p className="text-[10px] text-slate-400 font-sans tracking-wide truncate hidden sm:block">
                Autonomous Underwater Surveillance Submarine · shore-station console · engineering prototype
              </p>
            </div>
          </div>

          {/* Right Top Status Widgets (Matching Screenshot) */}
          <div className="flex items-center space-x-4 lg:space-x-6 text-xs font-mono">
            {/* MISSION */}
            <div className="hidden md:flex flex-col text-right">
              <span className="text-[9px] text-slate-400 uppercase tracking-widest font-semibold">MISSION</span>
              <div className="truncate max-w-[220px]">
                <span className="text-cyan-tactical font-bold mr-1.5">{currentScenario.id}</span>
                <span className="text-slate-200 text-[11px]">{currentScenario.name.split('—')[0]}</span>
              </div>
            </div>

            {/* VEHICLE · MODE */}
            <div className="flex flex-col text-right">
              <span className="text-[9px] text-slate-400 uppercase tracking-widest font-semibold">VEHICLE · MODE</span>
              <div className="flex items-center space-x-1.5 justify-end">
                <span className="font-bold text-white text-[11px]">AUSS–01</span>
                <span className="px-1.5 py-0.2 rounded border border-emerald-400/80 bg-emerald-950/40 text-emerald-400 font-bold text-[10px] tracking-wider uppercase">
                  {vehicleOperatingMode}
                </span>
              </div>
            </div>

            {/* SHORE LINK */}
            <div className="hidden sm:flex flex-col text-right">
              <span className="text-[9px] text-slate-400 uppercase tracking-widest font-semibold">SHORE LINK</span>
              <div className="flex items-center space-x-1.5 justify-end text-[11px]">
                <span className="inline-block w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                <span className="text-emerald-400 font-bold">ONLINE</span>
                <span className="text-slate-400 text-[10px]">ac 50 s</span>
              </div>
            </div>

            {/* DATA SOURCE BADGE (Purple border/background from screenshot) */}
            <div className="flex flex-col text-right">
              <span className="text-[9px] text-slate-400 uppercase tracking-widest font-semibold">DATA SOURCE</span>
              <div className="flex items-center space-x-1 justify-end">
                {operatingMode === 'SIMULATION' ? (
                  <span className="px-2 py-0.5 rounded border border-purple-500/80 bg-purple-950/50 text-purple-300 font-bold text-[10px] tracking-wider">
                    SIMULATED
                  </span>
                ) : (
                  <span className="px-2 py-0.5 rounded border border-emerald-500/80 bg-emerald-950/50 text-emerald-300 font-bold text-[10px] tracking-wider">
                    LIVE HARDWARE
                  </span>
                )}
                <span className="text-[9px] text-slate-400 hidden lg:inline">connected · offline n/a</span>
              </div>
            </div>
          </div>
        </div>

        {/* ROW 2: TIME, ALERTS, OPERATOR & AUDIO */}
        <div className="h-9 px-4 flex items-center justify-between bg-naval-900 border-b border-naval-750 text-xs font-mono">
          {/* Time Bar */}
          <div className="flex items-center space-x-2 text-[11px]">
            <span className="text-slate-400 text-[10px]">UTC · LOCAL (IST)</span>
            <span className="text-white font-bold">{utcTime}</span>
            <span className="text-slate-400">·</span>
            <span className="text-cyan-300 font-bold">{istTime}</span>
          </div>

          {/* Right Sub-Controls: Alerts badge, Operator, Audio, Mode switch */}
          <div className="flex items-center space-x-3">
            {/* Active Alerts Pill (Matching Amber screenshot) */}
            <button
              onClick={onToggleAlertsDrawer}
              className={`flex items-center space-x-1.5 px-2 py-0.5 rounded border text-[11px] font-bold transition-all ${
                activeAlerts.length > 0
                  ? 'bg-amber-500/20 border-amber-500/80 text-amber-300 hover:bg-amber-500/30 shadow-[0_0_8px_rgba(245,158,11,0.2)]'
                  : 'bg-naval-800 border-naval-700 text-slate-400'
              }`}
            >
              <Bell className="w-3 h-3 text-amber-400" />
              <span>{activeAlerts.length} ACTIVE</span>
              <span className="text-[10px] text-amber-400/80 font-normal">{unackAlertsCount} unack</span>
            </button>

            {/* Operator Profile Dropdown */}
            <div className="relative">
              <button
                onClick={() => setOperatorDropdownOpen(!operatorDropdownOpen)}
                className="flex items-center space-x-1.5 px-2 py-0.5 rounded bg-naval-850 hover:bg-naval-800 border border-naval-700/80 text-slate-200 text-[11px]"
              >
                <User className="w-3 h-3 text-cyan-tactical" />
                <span className="text-slate-400 text-[10px] hidden sm:inline">OPERATOR</span>
                <span className="font-semibold text-white">{currentOperator.displayName} · {currentOperator.role.replace('_', ' ')}</span>
                <ChevronDown className="w-3 h-3 text-slate-400" />
              </button>

              {operatorDropdownOpen && (
                <div className="absolute right-0 mt-1 w-64 bg-naval-900 border border-naval-700 rounded shadow-2xl py-1 z-50">
                  <div className="px-3 py-1.5 border-b border-naval-750 text-[10px] text-slate-400 uppercase font-semibold">
                    Change Operator Role
                  </div>
                  {(['COMMAND_OFFICER', 'SYSTEMS_ENGINEER', 'SURVEILLANCE_ANALYST', 'OBSERVER'] as OperatorRole[]).map((role) => (
                    <button
                      key={role}
                      onClick={() => handleRoleSelect(role)}
                      className={`w-full text-left px-3 py-1.5 text-xs hover:bg-naval-800 transition-colors flex items-center justify-between ${
                        currentOperator.role === role ? 'text-cyan-tactical font-bold bg-naval-850' : 'text-slate-300'
                      }`}
                    >
                      <span>{role.replace('_', ' ')}</span>
                      {currentOperator.role === role && <CheckCircle2 className="w-3.5 h-3.5 text-cyan-tactical" />}
                    </button>
                  ))}
                </div>
              )}
            </div>

            {/* Backend Connectivity Status (XAMPP PHP / FastAPI WS / Local Simulation) */}
            <div className="hidden md:flex items-center space-x-1.5 text-[10px] text-slate-400" title={backendConnected ? `Connected to ${backendType === 'XAMPP_PHP' ? 'XAMPP Apache PHP & MySQL' : 'FastAPI ROS 2 WebSocket'}` : "Local Standalone Simulation"}>
              <Server className={`w-3 h-3 ${backendConnected ? 'text-emerald-400' : 'text-amber-400'}`} />
              <span className={`font-mono text-[10px] ${backendConnected ? 'text-emerald-300 font-bold' : 'text-amber-300'}`}>
                {backendType === 'XAMPP_PHP' ? 'XAMPP PHP' : backendType === 'FASTAPI_WS' ? 'FASTAPI WS' : 'LOCAL SIM'}
              </span>
            </div>

            {/* Audio Mute Toggle */}
            <button
              onClick={() => setAudioMuted(!audioMuted)}
              className="p-1 rounded bg-naval-850 hover:bg-naval-800 text-slate-400 hover:text-white border border-naval-700/60"
              title={audioMuted ? "Unmute Tactical Chimes" : "Mute Tactical Chimes"}
            >
              {audioMuted ? <VolumeX className="w-3.5 h-3.5 text-slate-500" /> : <Volume2 className="w-3.5 h-3.5 text-cyan-400" />}
            </button>
          </div>
        </div>

        {/* ROW 3: SIMULATION CONTROL SUB-BAR (Exact Match to Screenshot 1 & 2) */}
        <div className="h-10 px-4 flex items-center justify-between bg-naval-950 border-b border-naval-750 text-xs font-mono">
          <div className="flex items-center space-x-3 flex-1 min-w-0 mr-4">
            {/* Purple SIMULATION CONTROL label */}
            <span className="text-purple-400 font-bold uppercase tracking-wider text-[11px] flex-shrink-0">
              SIMULATION CONTROL
            </span>

            {/* Scenario Dropdown */}
            <select
              value={activeScenarioId}
              onChange={(e) => setScenario(e.target.value)}
              className="bg-naval-900 border border-naval-700 text-slate-200 text-xs rounded px-2 py-1 outline-none focus:border-purple-500 transition-colors truncate max-w-[260px]"
            >
              {SCENARIOS.map((scen) => (
                <option key={scen.id} value={scen.id}>
                  {scen.id} · {scen.name}
                </option>
              ))}
            </select>

            {/* Pause / Resume Button */}
            <button
              onClick={isPaused ? resumeSimulation : pauseSimulation}
              className={`flex items-center space-x-1 px-2.5 py-1 rounded text-xs border transition-colors flex-shrink-0 ${
                isPaused
                  ? 'bg-purple-900/40 border-purple-500 text-purple-200 hover:bg-purple-900/60'
                  : 'bg-naval-850 border-naval-700 text-slate-300 hover:bg-naval-800'
              }`}
            >
              {isPaused ? <Play className="w-3 h-3 text-purple-400 fill-current" /> : <Pause className="w-3 h-3 text-purple-400" />}
              <span>{isPaused ? 'Resume' : 'Pause'}</span>
            </button>

            {/* Restart Button */}
            <button
              onClick={restartSimulation}
              className="flex items-center space-x-1 px-2 py-1 rounded bg-naval-850 border border-naval-700 text-slate-300 hover:bg-naval-800 transition-colors flex-shrink-0"
              title="Restart Simulation"
            >
              <RotateCcw className="w-3 h-3 text-slate-400" />
              <span>Restart</span>
            </button>

            {/* Speed Dropdown */}
            <div className="flex items-center space-x-1 flex-shrink-0">
              <span className="text-slate-400 text-[10px]">Speed</span>
              <select
                value={simulationSpeed}
                onChange={(e) => setSimulationSpeed(Number(e.target.value))}
                className="bg-naval-900 border border-naval-700 text-purple-300 font-bold text-xs rounded px-1.5 py-1 outline-none focus:border-purple-500"
              >
                <option value={1}>1×</option>
                <option value={2}>2×</option>
                <option value={5}>5×</option>
                <option value={10}>10×</option>
                <option value={20}>20×</option>
                <option value={60}>60×</option>
              </select>
            </div>

            {/* Time Indicator & Timeline Range Scrubber */}
            <div className="flex items-center space-x-2 flex-1 min-w-[200px] max-w-[450px]">
              <span className="text-white font-bold text-[11px] flex-shrink-0">
                T+{formatTime(currentTimeS)}
              </span>

              {/* Purple Timeline Scrubber Slider */}
              <input
                type="range"
                min={0}
                max={totalDurationS}
                value={currentTimeS}
                onChange={(e) => setSimulationTime(Number(e.target.value))}
                className="w-full accent-purple-500 h-1.5 bg-naval-800 rounded-lg cursor-pointer"
              />

              <span className="text-slate-400 text-[10px] flex-shrink-0">
                / {formatTime(totalDurationS)}
              </span>
            </div>
          </div>

          {/* Right helper text */}
          <div className="hidden xl:block text-[10px] text-slate-500 italic flex-shrink-0">
            Replay of a synthetic SITL-style dataset · no hardware is connected
          </div>
        </div>
      </header>

      {/* Safety Mode Switch Confirmation Modal */}
      {modeConfirmModalOpen && (
        <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-4 select-none">
          <div className="bg-naval-900 border-2 border-amber-500/80 rounded-lg max-w-md w-full p-6 shadow-[0_0_40px_rgba(245,158,11,0.3)]">
            <div className="flex items-center space-x-3 mb-4">
              <AlertTriangle className="w-6 h-6 text-amber-400 flex-shrink-0" />
              <h3 className="font-mono font-bold text-sm text-white">SWITCH TO LIVE HARDWARE MODE</h3>
            </div>
            <p className="text-xs text-slate-300 mb-4 leading-relaxed">
              You are about to switch from <b className="text-purple-400">SIMULATION</b> to <b className="text-emerald-400">LIVE HARDWARE</b>. 
              Live hardware mode will attempt to connect to the configured vehicle bridge. If no vehicle is physically connected, 
              sensor and navigation fields will honestly display <b className="text-amber-400">Not Connected / Awaiting Integration</b>.
            </p>
            <div className="flex justify-end space-x-3 font-mono text-xs">
              <button
                onClick={() => setModeConfirmModalOpen(false)}
                className="px-4 py-2 rounded bg-naval-800 text-slate-300 hover:bg-naval-750"
              >
                CANCEL
              </button>
              <button
                onClick={confirmSwitchToLive}
                className="px-4 py-2 rounded bg-amber-500 text-black font-bold hover:bg-amber-400"
              >
                CONFIRM SWITCH
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
};

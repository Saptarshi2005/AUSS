import React, { useState } from 'react';
import {
  Users,
  ShieldCheck,
  CheckCircle2,
  AlertTriangle,
  UserCheck,
  Key,
  Layers,
  Clock,
} from 'lucide-react';
import { useAuth, OperatorRole } from '../../context/AuthContext';

interface RolePermission {
  role: OperatorRole;
  title: string;
  badge: string;
  permissions: {
    canLaunch: boolean;
    canOverrideFailsafe: boolean;
    canArmThrusters: boolean;
    canClassifyThreats: boolean;
    canEditConfig: boolean;
  };
  description: string;
}

export const OperatorManagement: React.FC = () => {
  const { currentOperator, setOperatorRole } = useAuth();
  const [switchNotice, setSwitchNotice] = useState<string | null>(null);

  const roles: RolePermission[] = [
    {
      role: 'COMMANDER',
      title: 'Mission Commander',
      badge: 'bg-red-950 text-red-300 border-red-500',
      permissions: { canLaunch: true, canOverrideFailsafe: true, canArmThrusters: true, canClassifyThreats: true, canEditConfig: true },
      description: 'Full unconstrained authorization over vehicle deployment, acoustic recall, emergency scuttle, and security thresholds.',
    },
    {
      role: 'OPERATOR',
      title: 'Mission Operator (Duty Operator)',
      badge: 'bg-cyan-950 text-cyan-300 border-cyan-500',
      permissions: { canLaunch: true, canOverrideFailsafe: false, canArmThrusters: true, canClassifyThreats: true, canEditConfig: false },
      description: 'Standard operational watchstander: controls waypoints, monitors vehicle kinematics, initiates survey sweeps.',
    },
    {
      role: 'SURVEILLANCE',
      title: 'Surveillance Officer',
      badge: 'bg-purple-950 text-purple-300 border-purple-500',
      permissions: { canLaunch: false, canOverrideFailsafe: false, canArmThrusters: false, canClassifyThreats: true, canEditConfig: false },
      description: 'Specialist for acoustic sonar, optical feeds, thermal imaging review, and YOLOv8 contact threat validation.',
    },
    {
      role: 'ENGINEER',
      title: 'Systems & Hardware Engineer',
      badge: 'bg-amber-950 text-amber-300 border-amber-500',
      permissions: { canLaunch: false, canOverrideFailsafe: true, canArmThrusters: true, canClassifyThreats: false, canEditConfig: true },
      description: 'Diagnostics specialist: calibrates pressure sensors, tunes PID thruster gains, manages battery BMS balancing.',
    },
    {
      role: 'OBSERVER',
      title: 'Observer (Read-Only)',
      badge: 'bg-naval-800 text-slate-300 border-naval-700',
      permissions: { canLaunch: false, canOverrideFailsafe: false, canArmThrusters: false, canClassifyThreats: false, canEditConfig: false },
      description: 'Auditor & visitor role: read-only visualization of live telemetry, map, and recordings with all control interlocks locked.',
    },
  ];

  const handleSelectRole = (r: OperatorRole, title: string) => {
    setOperatorRole(r);
    setSwitchNotice(`Operator role updated to: ${title}. Controls re-indexed.`);
    setTimeout(() => setSwitchNotice(null), 3000);
  };

  return (
    <div className="space-y-4 font-sans text-slate-100 select-none pb-12">
      {/* Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 bg-naval-900 border border-naval-700/80 rounded p-3">
        <div>
          <div className="flex items-center space-x-2">
            <Users className="w-5 h-5 text-cyan-tactical" />
            <h2 className="font-mono font-bold text-sm text-white tracking-wider">
              30 · OPERATOR MANAGEMENT & AUTHORIZATION ROLES
            </h2>
            <span className="px-2 py-0.5 rounded text-[10px] font-mono font-bold bg-cyan-950 border border-cyan-500/80 text-cyan-300">
              ACTIVE: {currentOperator.role}
            </span>
          </div>
          <p className="text-[11px] text-slate-400 font-mono mt-0.5">
            Role-Based Access Control (RBAC) · Interlock gatekeepers for flight control, thruster testing, and threat review
          </p>
        </div>
      </div>

      {switchNotice && (
        <div className="p-2.5 rounded bg-naval-900 border border-emerald-500 text-emerald-300 text-xs font-mono flex items-center space-x-2">
          <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />
          <span>{switchNotice}</span>
        </div>
      )}

      {/* Role Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 font-mono text-xs">
        {roles.map((r) => {
          const isActive = currentOperator.role === r.role;
          return (
            <div
              key={r.role}
              className={`p-4 rounded border flex flex-col justify-between space-y-3 transition-all ${
                isActive
                  ? 'bg-cyan-950/40 border-cyan-500 shadow-tactical-cyan ring-1 ring-cyan-400'
                  : 'bg-naval-900 border-naval-700/80 hover:border-slate-500'
              }`}
            >
              <div className="space-y-2">
                <div className="flex justify-between items-center">
                  <span className={`px-2 py-0.5 rounded text-[10px] font-bold border ${r.badge}`}>
                    {r.role}
                  </span>
                  {isActive && (
                    <span className="text-cyan-tactical text-[10px] font-bold flex items-center space-x-1">
                      <CheckCircle2 className="w-3.5 h-3.5" />
                      <span>CURRENT ROLE</span>
                    </span>
                  )}
                </div>

                <h3 className="text-white font-bold text-sm">{r.title}</h3>

                <p className="font-sans text-[11px] text-slate-300 leading-relaxed">
                  {r.description}
                </p>

                {/* Permissions matrix */}
                <div className="pt-2 border-t border-naval-750 space-y-1 text-[10px]">
                  <div className="flex justify-between">
                    <span className="text-slate-400">Launch Mission:</span>
                    <span className={r.permissions.canLaunch ? 'text-emerald-400 font-bold' : 'text-slate-600'}>
                      {r.permissions.canLaunch ? 'YES' : 'NO'}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400">Arm Thrusters:</span>
                    <span className={r.permissions.canArmThrusters ? 'text-emerald-400 font-bold' : 'text-slate-600'}>
                      {r.permissions.canArmThrusters ? 'YES' : 'NO'}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400">Failsafe Override:</span>
                    <span className={r.permissions.canOverrideFailsafe ? 'text-emerald-400 font-bold' : 'text-slate-600'}>
                      {r.permissions.canOverrideFailsafe ? 'YES' : 'NO'}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400">Classify Threats:</span>
                    <span className={r.permissions.canClassifyThreats ? 'text-emerald-400 font-bold' : 'text-slate-600'}>
                      {r.permissions.canClassifyThreats ? 'YES' : 'NO'}
                    </span>
                  </div>
                </div>
              </div>

              <div className="pt-2 border-t border-naval-750">
                <button
                  onClick={() => handleSelectRole(r.role, r.title)}
                  disabled={isActive}
                  className={`w-full py-1.5 rounded font-bold text-xs transition-colors ${
                    isActive
                      ? 'bg-cyan-500/20 text-cyan-tactical border border-cyan-500/40 cursor-default'
                      : 'bg-naval-800 hover:bg-naval-750 text-slate-200 border border-naval-700'
                  }`}
                >
                  {isActive ? 'Active Operator Role' : 'Switch to this Role'}
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

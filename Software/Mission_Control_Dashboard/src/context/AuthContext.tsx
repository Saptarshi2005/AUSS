import React, { createContext, useContext, useState, ReactNode } from 'react';

export type OperatorRole = 
  | 'COMMAND_OFFICER' 
  | 'SYSTEMS_ENGINEER' 
  | 'SURVEILLANCE_ANALYST' 
  | 'OBSERVER'
  | 'COMMANDER'
  | 'OPERATOR'
  | 'SURVEILLANCE'
  | 'ENGINEER';

export interface OperatorProfile {
  id: string;
  name: string;
  displayName: string;
  rank: string;
  callsign: string;
  role: OperatorRole;
  badgeNumber: string;
  station: string;
}

export interface OperatorAuditLog {
  id: string;
  timestamp: string;
  operatorName: string;
  action: string;
  target: string;
  status: 'SUCCESS' | 'CANCELLED' | 'UNAUTHORIZED';
}

const DEFAULT_OPERATORS: Record<string, OperatorProfile> = {
  COMMAND_OFFICER: {
    id: 'OP-01',
    name: 'Capt. Saptarshi Majumder',
    displayName: 'Duty operator',
    rank: 'Naval Mission Commander',
    callsign: 'TRIDENT-LEAD',
    role: 'COMMAND_OFFICER',
    badgeNumber: 'ECE-2026-NAV-01',
    station: 'Primary Tactical Command Desk',
  },
  OPERATOR: {
    id: 'OP-02',
    name: 'Duty operator',
    displayName: 'Duty operator',
    rank: 'Mission Operator',
    callsign: 'AUSS-DUTY',
    role: 'OPERATOR',
    badgeNumber: 'ECE-2026-OP-01',
    station: 'Shore Command Desk',
  },
  COMMANDER: {
    id: 'OP-01',
    name: 'Capt. Saptarshi Majumder',
    displayName: 'Duty operator',
    rank: 'Naval Mission Commander',
    callsign: 'TRIDENT-LEAD',
    role: 'COMMANDER',
    badgeNumber: 'ECE-2026-NAV-01',
    station: 'Primary Tactical Command Desk',
  },
  SYSTEMS_ENGINEER: {
    id: 'OP-03',
    name: 'Lt. Commander A. Sen',
    displayName: 'Systems Engineer',
    rank: 'Lead Robotics & Avionics Engineer',
    callsign: 'CIRCUIT-ACTUAL',
    role: 'SYSTEMS_ENGINEER',
    badgeNumber: 'ECE-2026-ENG-08',
    station: 'Subsea Hardware Diagnostics Station',
  },
  ENGINEER: {
    id: 'OP-03',
    name: 'Lt. Commander A. Sen',
    displayName: 'Systems Engineer',
    rank: 'Lead Robotics & Avionics Engineer',
    callsign: 'CIRCUIT-ACTUAL',
    role: 'ENGINEER',
    badgeNumber: 'ECE-2026-ENG-08',
    station: 'Subsea Hardware Diagnostics Station',
  },
  SURVEILLANCE_ANALYST: {
    id: 'OP-04',
    name: 'Sub-Lt. K. Varma',
    displayName: 'Surveillance Officer',
    rank: 'Acoustic & AI Threat Specialist',
    callsign: 'ECHO-EYE',
    role: 'SURVEILLANCE_ANALYST',
    badgeNumber: 'ECE-2026-SONAR-14',
    station: 'Sonar & Vision Analysis Console',
  },
  SURVEILLANCE: {
    id: 'OP-04',
    name: 'Sub-Lt. K. Varma',
    displayName: 'Surveillance Officer',
    rank: 'Acoustic & AI Threat Specialist',
    callsign: 'ECHO-EYE',
    role: 'SURVEILLANCE',
    badgeNumber: 'ECE-2026-SONAR-14',
    station: 'Sonar & Vision Analysis Console',
  },
  OBSERVER: {
    id: 'OP-05',
    name: 'Academic Project Evaluator',
    displayName: 'Observer (Read-Only)',
    rank: 'Faculty Reviewer / Visitor',
    callsign: 'EVAL-01',
    role: 'OBSERVER',
    badgeNumber: 'ECE-2026-EXT-02',
    station: 'Remote Viewing Terminal',
  },
};

interface AuthContextType {
  currentOperator: OperatorProfile;
  setOperatorRole: (role: OperatorRole) => void;
  auditLogs: OperatorAuditLog[];
  logOperatorAction: (action: string, target: string, status?: 'SUCCESS' | 'CANCELLED' | 'UNAUTHORIZED') => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [currentOperator, setCurrentOperator] = useState<OperatorProfile>(DEFAULT_OPERATORS.OPERATOR || DEFAULT_OPERATORS.COMMAND_OFFICER);
  const [auditLogs, setAuditLogs] = useState<OperatorAuditLog[]>([
    {
      id: 'LOG-INIT',
      timestamp: new Date().toISOString(),
      operatorName: 'Capt. Saptarshi Majumder',
      action: 'SYSTEM_SESSION_START',
      target: 'AUSS Shore Command Console',
      status: 'SUCCESS',
    },
  ]);

  const setOperatorRole = (role: OperatorRole) => {
    const profile = DEFAULT_OPERATORS[role] || DEFAULT_OPERATORS.OPERATOR;
    setCurrentOperator(profile);
    logOperatorAction('ROLE_SWITCH', `Switched operator role to ${role}`, 'SUCCESS');
  };

  const logOperatorAction = (
    action: string, 
    target: string, 
    status: 'SUCCESS' | 'CANCELLED' | 'UNAUTHORIZED' = 'SUCCESS'
  ) => {
    const newEntry: OperatorAuditLog = {
      id: `LOG-${Date.now().toString(36).toUpperCase()}`,
      timestamp: new Date().toISOString(),
      operatorName: currentOperator.name,
      action,
      target,
      status,
    };
    setAuditLogs(prev => [newEntry, ...prev.slice(0, 99)]);
  };

  return (
    <AuthContext.Provider value={{ currentOperator, setOperatorRole, auditLogs, logOperatorAction }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

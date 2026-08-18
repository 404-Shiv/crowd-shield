import React, { useState } from 'react';
import { useWebSocket } from './useWebSocket';
import CommandCenter from './components/CommandCenter';
import CitizenPWA from './components/CitizenPWA';
import SecurityPWA from './components/SecurityPWA';
import IncidentReportModal from './components/IncidentReportModal';
import { Shield, Play, LayoutDashboard, Smartphone, ShieldCheck } from 'lucide-react';

export default function App() {
  const wsUrl = `ws://${window.location.hostname}:8000/ws/telemetry`;
  const { state, connected } = useWebSocket(wsUrl);
  const [activeTab, setActiveTab] = useState('command'); // command, citizen, security
  const [isDemoRunning, setIsDemoRunning] = useState(false);
  const [showReportModal, setShowReportModal] = useState(false);

  const handleStartDemo = async () => {
    setIsDemoRunning(true);
    try {
      await fetch(`http://${window.location.hostname}:8000/api/demo/start`, { method: 'POST' });
    } catch (e) {
      console.error("Failed to start demo", e);
    }
  };

  const handleApproveAction = async () => {
    try {
      await fetch(`http://${window.location.hostname}:8000/api/approve-action`, { method: 'POST' });
    } catch (e) {
      console.error("Failed to approve action", e);
    }
  };

  const handleCompleteTask = async () => {
    try {
      await fetch(`http://${window.location.hostname}:8000/api/complete-task`, { method: 'POST' });
    } catch (e) {
      console.error("Failed to complete task", e);
    }
  };

  const handleResolveIncident = async () => {
    try {
      await fetch(`http://${window.location.hostname}:8000/api/resolve-incident`, { method: 'POST' });
      setShowReportModal(true);
      setIsDemoRunning(false);
    } catch (e) {
      console.error("Failed to resolve incident", e);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col font-sans selection:bg-blue-500 selection:text-white">
      {/* Header Bar */}
      <header className="bg-slate-900/90 backdrop-blur-md border-b border-slate-800 sticky top-0 z-40 px-6 py-3 flex items-center justify-between shadow-xl">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-tr from-blue-600 to-indigo-600 rounded-xl shadow-md">
            <Shield className="w-6 h-6 text-white" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-xl font-black tracking-tight bg-gradient-to-r from-blue-400 to-indigo-300 bg-clip-text text-transparent">
                CrowdShield 2.0
              </h1>
              <span className="text-[10px] font-bold bg-blue-500/20 text-blue-300 border border-blue-500/30 px-2 py-0.5 rounded-full uppercase">
                AI Crowd Intelligence
              </span>
            </div>
            <p className="text-xs text-slate-400 font-medium">Proactive Decision Support System</p>
          </div>
        </div>

        {/* View Switcher Tabs */}
        <div className="flex items-center gap-1 bg-slate-950 p-1.5 rounded-xl border border-slate-800">
          <button
            onClick={() => setActiveTab('command')}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-1.5 ${
              activeTab === 'command' ? 'bg-blue-600 text-white shadow-md' : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            <LayoutDashboard className="w-3.5 h-3.5" /> Command Center
          </button>
          <button
            onClick={() => setActiveTab('citizen')}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-1.5 ${
              activeTab === 'citizen' ? 'bg-blue-600 text-white shadow-md' : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            <Smartphone className="w-3.5 h-3.5" /> Citizen PWA
          </button>
          <button
            onClick={() => setActiveTab('security')}
            className={`px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-1.5 ${
              activeTab === 'security' ? 'bg-blue-600 text-white shadow-md' : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            <ShieldCheck className="w-3.5 h-3.5" /> Security PWA
          </button>
        </div>

        {/* Demo Controller Button & Connection Status */}
        <div className="flex items-center gap-3">
          <button
            onClick={handleStartDemo}
            disabled={isDemoRunning}
            className="px-4 py-2 bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 disabled:opacity-50 text-white font-bold rounded-xl shadow-lg transition flex items-center gap-2 text-xs"
          >
            <Play className="w-4 h-4 fill-white" />
            {isDemoRunning ? 'Executing Demo Workflow...' : '▶ Run Live Demo Workflow'}
          </button>

          <div className="flex items-center gap-1.5 text-xs font-mono bg-slate-950 px-3 py-1.5 rounded-lg border border-slate-800">
            <span className={`w-2 h-2 rounded-full ${connected ? 'bg-emerald-500 animate-ping' : 'bg-red-500'}`}></span>
            <span className="text-slate-400">{connected ? 'ONLINE' : 'CONNECTING...'}</span>
          </div>
        </div>
      </header>

      {/* Main Content Area */}
      <main className="flex-1 p-6 max-w-7xl w-full mx-auto">
        {/* Stage Progress Banner */}
        <div className="mb-6 p-3 bg-slate-900/60 border border-slate-800/80 rounded-xl flex items-center justify-between text-xs">
          <div className="flex items-center gap-2">
            <span className="font-bold text-slate-400">Current Demo Stage:</span>
            <span className="font-mono text-blue-400 font-semibold px-2 py-0.5 bg-blue-500/10 rounded-md">
              {state.stage_name || 'Normal Operations'}
            </span>
          </div>
          {state.risk.level !== 'LOW' && (
            <div className="text-amber-400 font-semibold flex items-center gap-1">
              ⚠️ Live Incident Active ({state.risk.level} Risk)
            </div>
          )}
        </div>

        {activeTab === 'command' && (
          <CommandCenter
            state={state}
            onApprove={handleApproveAction}
            onResolve={handleResolveIncident}
          />
        )}

        {activeTab === 'citizen' && (
          <div className="py-6">
            <CitizenPWA state={state} />
          </div>
        )}

        {activeTab === 'security' && (
          <div className="py-6">
            <SecurityPWA state={state} onCompleteTask={handleCompleteTask} />
          </div>
        )}
      </main>

      {/* Incident Report Modal */}
      {showReportModal && (
        <IncidentReportModal
          report={state.latest_report}
          onClose={() => setShowReportModal(false)}
        />
      )}
    </div>
  );
}

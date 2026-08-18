import React from 'react';
import { ShieldCheck, CheckCircle2, Clock, MapPin, Radio } from 'lucide-react';

export default function SecurityPWA({ state, onCompleteTask }) {
  const { risk, action_status } = state;

  return (
    <div className="max-w-sm mx-auto bg-slate-950 border border-slate-800 rounded-3xl overflow-hidden shadow-2xl p-5 text-slate-100 space-y-5">
      {/* Officer Header */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-3">
        <div className="flex items-center gap-2">
          <ShieldCheck className="w-5 h-5 text-purple-400" />
          <span className="font-bold text-sm tracking-wide text-purple-400">CrowdShield Response</span>
        </div>
        <span className="text-[10px] font-mono bg-purple-500/20 text-purple-300 px-2 py-0.5 rounded-full flex items-center gap-1">
          <Radio className="w-3 h-3 animate-pulse" /> Dispatch Active
        </span>
      </div>

      {/* Officer Profile Badge */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3 flex items-center justify-between">
        <div>
          <div className="text-[10px] font-semibold text-slate-400 uppercase">Assigned Unit</div>
          <div className="text-xs font-bold text-slate-200">Rapid Response Unit 4</div>
        </div>
        <span className="text-xs font-mono bg-slate-800 px-2.5 py-1 rounded-lg text-slate-300">ID: Officer-402</span>
      </div>

      {/* Task Card */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div className="flex items-center justify-between text-xs font-bold text-slate-400 uppercase tracking-wider">
          <span>Active Command Task</span>
          <span className="flex items-center gap-1 text-[10px] text-amber-400"><Clock className="w-3 h-3" /> Urgent</span>
        </div>

        <div className="p-3 bg-purple-950/30 border border-purple-800/40 rounded-xl space-y-2">
          <div className="text-sm font-bold text-purple-200">
            {action_status === 'APPROVED' || action_status === 'COMPLETED'
              ? risk.recommended_action
              : 'Standby for Command Center Dispatch'}
          </div>
          <div className="text-xs text-slate-400 flex items-center gap-1">
            <MapPin className="w-3.5 h-3.5 text-purple-400" /> Sector 4 Exit Corridor D
          </div>
        </div>

        {action_status === 'APPROVED' && (
          <button
            onClick={onCompleteTask}
            className="w-full py-3 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-xl shadow-lg transition flex items-center justify-center gap-2 text-xs"
          >
            <CheckCircle2 className="w-4 h-4" /> Mark Task Completed
          </button>
        )}

        {action_status === 'COMPLETED' && (
          <div className="p-3 bg-emerald-500/10 border border-emerald-500/30 rounded-xl text-center text-xs font-bold text-emerald-400 flex items-center justify-center gap-1.5">
            <CheckCircle2 className="w-4 h-4" /> Task Executed & Confirmed
          </div>
        )}
      </div>
    </div>
  );
}

import React from 'react';
import { ShieldAlert, Navigation, AlertTriangle, CheckCircle, MapPin, Route } from 'lucide-react';

export default function CitizenPWA({ state }) {
  const { risk, metrics, safe_route } = state;
  const isHigh = risk.level === 'HIGH' || risk.level === 'CRITICAL';
  const route = safe_route || {
    path_display: "Main Gate A ➔ Zone A Concourse ➔ Exit D Emergency",
    is_rerouted: false,
    estimated_time_mins: 1.2,
    route_status: "STANDARD PATH"
  };

  return (
    <div className="max-w-sm mx-auto bg-slate-950 border border-slate-800 rounded-3xl overflow-hidden shadow-2xl p-5 text-slate-100 space-y-5">
      {/* Mobile Header Bar */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-3">
        <div className="flex items-center gap-2">
          <ShieldAlert className="w-5 h-5 text-blue-400" />
          <span className="font-bold text-sm tracking-wide text-blue-400">CrowdShield Citizen</span>
        </div>
        <span className="text-[10px] font-mono bg-blue-500/20 text-blue-300 px-2 py-0.5 rounded-full">GPS Live</span>
      </div>

      {/* Current Location Badge */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3.5 flex items-center gap-3">
        <MapPin className="w-5 h-5 text-emerald-400 shrink-0" />
        <div>
          <div className="text-[10px] font-semibold text-slate-400 uppercase">Current Location</div>
          <div className="text-xs font-bold text-slate-200">Main Gate Sector 4</div>
        </div>
      </div>

      {/* Safety Alert Box */}
      <div className={`p-4 rounded-2xl border ${isHigh ? 'bg-red-950/40 border-red-800/60 text-red-200' : 'bg-emerald-950/30 border-emerald-800/40 text-emerald-200'} space-y-2`}>
        <div className="flex items-center gap-2 font-bold text-sm">
          {isHigh ? <AlertTriangle className="w-5 h-5 text-red-400" /> : <CheckCircle className="w-5 h-5 text-emerald-400" />}
          <span>{isHigh ? 'CONGESTION WARNING' : 'AREA CLEAR'}</span>
        </div>
        <p className="text-xs leading-relaxed opacity-90">
          {isHigh
            ? 'Heavy crowd density detected in Zone A Concourse. NetworkX Safe Route Engine has automatically rerouted foot traffic.'
            : 'Normal crowd density. Walking routes clear and moving at steady pace.'}
        </p>
      </div>

      {/* NetworkX Safe Evacuation Route Engine Box */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2 font-bold text-xs text-blue-400 uppercase tracking-wider">
            <Route className="w-4 h-4" /> Graph Safe Path Engine
          </div>
          <span className={`text-[10px] font-bold px-2 py-0.5 rounded-md ${route.is_rerouted ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30' : 'bg-emerald-500/20 text-emerald-300'}`}>
            {route.route_status}
          </span>
        </div>

        <div className="p-3 bg-blue-950/40 border border-blue-800/30 rounded-xl space-y-2">
          <div className="text-xs font-bold text-slate-100 leading-snug">
            {route.path_display}
          </div>
          <div className="text-[11px] text-slate-400 flex items-center justify-between">
            <span>Est. Walking Time: <strong className="text-blue-300">{route.estimated_time_mins} mins</strong></span>
            <span>Occupancy: <strong>{metrics.occupancy_pct}%</strong></span>
          </div>
        </div>

        <div className="h-24 bg-slate-950 rounded-xl border border-slate-800 relative flex items-center justify-center overflow-hidden p-3 text-center">
          <div className="absolute inset-0 bg-[radial-gradient(#3b82f6_1px,transparent_1px)] [background-size:12px_12px] opacity-20"></div>
          <span className="text-[10px] font-mono text-blue-300 bg-slate-900/90 px-3 py-1.5 rounded-lg border border-slate-800 z-10">
            Dijkstra Weighted Path: Risk Penalized
          </span>
        </div>
      </div>
    </div>
  );
}

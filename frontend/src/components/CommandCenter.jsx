import React from 'react';
import CCTVCanvas from './CCTVCanvas';
import { Users, Gauge, Zap, AlertTriangle, ShieldCheck, ArrowRightLeft, Sparkles, CheckCircle2, FileText } from 'lucide-react';

export default function CommandCenter({ state, onApprove, onResolve }) {
  const { metrics, risk, ai_explanation, action_status, stage_name } = state;

  const getRiskColor = (level) => {
    switch (level) {
      case 'CRITICAL': return 'text-red-500 bg-red-500/10 border-red-500/30';
      case 'HIGH': return 'text-orange-500 bg-orange-500/10 border-orange-500/30';
      case 'MODERATE': return 'text-amber-400 bg-amber-400/10 border-amber-400/30';
      default: return 'text-emerald-400 bg-emerald-400/10 border-emerald-400/30';
    }
  };

  const isHighRisk = risk.level === 'HIGH' || risk.level === 'CRITICAL';

  return (
    <div className="space-y-6">
      {/* 5-Metric Analytics Bar */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
        <div className="bg-slate-900 border border-slate-800 p-4 rounded-xl shadow-lg flex items-center gap-3">
          <div className="p-2.5 bg-blue-500/10 text-blue-400 rounded-lg"><Users className="w-5 h-5" /></div>
          <div>
            <div className="text-xs font-medium text-slate-400">Person Count</div>
            <div className="text-2xl font-bold text-slate-100">{metrics.person_count}</div>
          </div>
        </div>

        <div className="bg-slate-900 border border-slate-800 p-4 rounded-xl shadow-lg flex items-center gap-3">
          <div className={`p-2.5 rounded-lg ${metrics.density > 3.0 ? 'bg-red-500/20 text-red-400' : 'bg-indigo-500/10 text-indigo-400'}`}>
            <Gauge className="w-5 h-5" />
          </div>
          <div>
            <div className="text-xs font-medium text-slate-400">Density (p/m²)</div>
            <div className={`text-2xl font-bold ${metrics.density > 3.0 ? 'text-red-400 font-black' : 'text-slate-100'}`}>
              {metrics.density}
            </div>
          </div>
        </div>

        <div className="bg-slate-900 border border-slate-800 p-4 rounded-xl shadow-lg flex items-center gap-3">
          <div className={`p-2.5 rounded-lg ${metrics.occupancy_pct > 75 ? 'bg-orange-500/20 text-orange-400' : 'bg-purple-500/10 text-purple-400'}`}>
            <Zap className="w-5 h-5" />
          </div>
          <div>
            <div className="text-xs font-medium text-slate-400">Zone Occupancy</div>
            <div className={`text-2xl font-bold ${metrics.occupancy_pct > 75 ? 'text-orange-400 font-black' : 'text-slate-100'}`}>
              {metrics.occupancy_pct}%
            </div>
          </div>
        </div>

        <div className="bg-slate-900 border border-slate-800 p-4 rounded-xl shadow-lg flex items-center gap-3">
          <div className={`p-2.5 rounded-lg ${metrics.avg_speed < 0.5 ? 'bg-amber-500/20 text-amber-400' : 'bg-emerald-500/10 text-emerald-400'}`}>
            <ShieldCheck className="w-5 h-5" />
          </div>
          <div>
            <div className="text-xs font-medium text-slate-400">Average Speed</div>
            <div className={`text-2xl font-bold ${metrics.avg_speed < 0.5 ? 'text-amber-400 font-black' : 'text-slate-100'}`}>
              {metrics.avg_speed} <span className="text-xs font-normal text-slate-400">m/s</span>
            </div>
          </div>
        </div>

        <div className="bg-slate-900 border border-slate-800 p-4 rounded-xl shadow-lg flex items-center gap-3 col-span-2 md:col-span-1">
          <div className={`p-2.5 rounded-lg ${metrics.counterflow ? 'bg-red-500/20 text-red-400 animate-pulse' : 'bg-slate-800 text-slate-400'}`}>
            <ArrowRightLeft className="w-5 h-5" />
          </div>
          <div>
            <div className="text-xs font-medium text-slate-400">Counterflow</div>
            <div className={`text-sm font-semibold ${metrics.counterflow ? 'text-red-400 font-bold' : 'text-slate-300'}`}>
              {metrics.counterflow ? 'DETECTED ⚠️' : 'Clear'}
            </div>
          </div>
        </div>
      </div>

      {/* Main Grid: Video + AI Decision Support */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Real CCTV Feed & Analytics Canvas */}
        <div className="lg:col-span-2 space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="text-lg font-semibold text-slate-200 flex items-center gap-2">
              <span className={`w-2.5 h-2.5 rounded-full ${isHighRisk ? 'bg-red-500 animate-ping' : 'bg-emerald-500'}`}></span>
              Real CCTV Video Stream & Bottleneck Analytics
            </h2>
            <span className="text-xs font-mono text-slate-300 bg-slate-800 px-3 py-1 rounded-md border border-slate-700">
              Stage: {stage_name}
            </span>
          </div>
          <CCTVCanvas metrics={metrics} riskLevel={risk.level} />
        </div>

        {/* Decision Support Panel */}
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 shadow-2xl flex flex-col justify-between space-y-4">
          <div>
            {/* Risk Gauge Header */}
            <div className="flex items-center justify-between pb-4 border-b border-slate-800">
              <div>
                <div className="text-xs font-medium text-slate-400 uppercase tracking-wider">Crowd Stampede Risk</div>
                <div className={`text-xl font-black mt-0.5 px-2.5 py-0.5 rounded-md border inline-block ${getRiskColor(risk.level)}`}>
                  {risk.level} ({risk.score}/100)
                </div>
              </div>
              <div className={`w-14 h-14 rounded-full border-4 ${isHighRisk ? 'border-red-500 text-red-400 bg-red-500/10' : 'border-slate-800 text-slate-200'} flex items-center justify-center font-black text-xl`}>
                {risk.score}
              </div>
            </div>

            {/* Reasons */}
            <div className="mt-4 space-y-2">
              <div className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Risk Factors Evaluated</div>
              <ul className="space-y-1.5 text-sm text-slate-300">
                {risk.reasons.map((r, i) => (
                  <li key={i} className="flex items-start gap-2 text-xs">
                    <AlertTriangle className={`w-4 h-4 shrink-0 mt-0.5 ${isHighRisk ? 'text-red-400' : 'text-amber-400'}`} />
                    <span>{r}</span>
                  </li>
                ))}
              </ul>
            </div>

            {/* Recommended Action */}
            <div className="mt-5 p-3.5 bg-blue-950/40 border border-blue-800/40 rounded-xl">
              <div className="text-xs font-bold text-blue-400 uppercase tracking-wider flex items-center gap-1.5">
                <ShieldCheck className="w-4 h-4" /> Endorsed Decision Support Action
              </div>
              <div className="text-sm font-bold text-slate-100 mt-1">
                {risk.recommended_action}
              </div>
            </div>

            {/* Gemini AI Explanation */}
            <div className="mt-4 p-3 bg-purple-950/30 border border-purple-800/30 rounded-xl space-y-1">
              <div className="text-xs font-bold text-purple-400 flex items-center gap-1.5">
                <Sparkles className="w-3.5 h-3.5 text-purple-400" /> Gemini Explanation
              </div>
              <p className="text-xs text-purple-200/90 leading-relaxed italic">
                "{ai_explanation}"
              </p>
            </div>
          </div>

          {/* Action Approval Buttons */}
          <div className="pt-4 border-t border-slate-800 space-y-2">
            {action_status === 'PROPOSED' && (
              <button
                onClick={onApprove}
                className="w-full py-3 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold rounded-xl shadow-lg transition flex items-center justify-center gap-2 text-sm"
              >
                <CheckCircle2 className="w-4 h-4" /> Officer Approve Recommendation
              </button>
            )}

            {action_status === 'APPROVED' && (
              <div className="p-3 bg-emerald-500/10 border border-emerald-500/30 rounded-xl text-center text-xs font-bold text-emerald-400 flex items-center justify-center gap-2">
                <CheckCircle2 className="w-4 h-4" /> Action Approved & Dispatched to Security PWA
              </div>
            )}

            {(action_status === 'APPROVED' || action_status === 'COMPLETED') && (
              <button
                onClick={onResolve}
                className="w-full py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 font-semibold rounded-xl border border-slate-700 transition flex items-center justify-center gap-2 text-xs"
              >
                <FileText className="w-4 h-4 text-purple-400" /> Resolve Incident & Generate Gemini Report
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

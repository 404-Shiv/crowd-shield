import React from 'react';
import { FileText, X, Sparkles, CheckCircle2 } from 'lucide-react';

export default function IncidentReportModal({ report, onClose }) {
  if (!report) return null;

  return (
    <div className="fixed inset-0 bg-slate-950/80 backdrop-blur-sm z-50 flex items-center justify-center p-4">
      <div className="bg-slate-900 border border-slate-800 rounded-2xl max-w-xl w-full p-6 space-y-5 shadow-2xl relative text-slate-100">
        <button
          onClick={onClose}
          className="absolute top-4 right-4 p-1.5 rounded-lg hover:bg-slate-800 text-slate-400 hover:text-slate-200"
        >
          <X className="w-5 h-5" />
        </button>

        <div className="flex items-center gap-3 border-b border-slate-800 pb-4">
          <div className="p-2.5 bg-purple-500/10 text-purple-400 rounded-xl">
            <Sparkles className="w-6 h-6" />
          </div>
          <div>
            <h3 className="text-lg font-bold text-slate-100">Gemini After-Action Incident Report</h3>
            <p className="text-xs text-slate-400">Automated Intelligence Summary & Decision Support Audit</p>
          </div>
        </div>

        <div className="space-y-3 text-xs leading-relaxed">
          <div className="p-3 bg-slate-950 rounded-xl border border-slate-800/80">
            <span className="font-bold text-purple-400 uppercase tracking-wider block mb-1">Executive Summary</span>
            <p className="text-slate-300">{report.summary}</p>
          </div>

          <div className="p-3 bg-slate-950 rounded-xl border border-slate-800/80">
            <span className="font-bold text-amber-400 uppercase tracking-wider block mb-1">Root Cause Analysis</span>
            <p className="text-slate-300">{report.cause}</p>
          </div>

          <div className="p-3 bg-slate-950 rounded-xl border border-slate-800/80">
            <span className="font-bold text-blue-400 uppercase tracking-wider block mb-1">Action Executed</span>
            <p className="text-slate-300">{report.action_taken}</p>
          </div>

          <div className="p-3 bg-emerald-950/30 rounded-xl border border-emerald-800/30">
            <span className="font-bold text-emerald-400 uppercase tracking-wider block mb-1 flex items-center gap-1">
              <CheckCircle2 className="w-3.5 h-3.5" /> Final Outcome
            </span>
            <p className="text-emerald-200">{report.outcome}</p>
          </div>
        </div>

        <div className="pt-2 text-right">
          <button
            onClick={onClose}
            className="px-5 py-2 bg-purple-600 hover:bg-purple-500 text-white font-bold rounded-xl text-xs transition"
          >
            Close Report
          </button>
        </div>
      </div>
    </div>
  );
}

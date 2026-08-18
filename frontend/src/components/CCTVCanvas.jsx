import React, { useEffect, useRef } from 'react';

export default function CCTVCanvas({ metrics, riskLevel }) {
  const videoRef = useRef(null);

  const isCritical = riskLevel === 'CRITICAL';
  const isHigh = riskLevel === 'HIGH' || isCritical;
  const isModerate = riskLevel === 'MODERATE';

  return (
    <div className="relative w-full h-[380px] bg-slate-950 rounded-xl overflow-hidden border border-slate-800 shadow-2xl">
      {/* Real YOLO11 Annotated CCTV Feed from PETS 2009 Dataset */}
      <img
        ref={videoRef}
        src="http://localhost:8001/video_feed"
        alt="Live CCTV Feed"
        className="w-full h-full object-cover"
      />

      {/* Overlay Banner & Warning Vector */}
      <div className="absolute top-3 left-3 bg-slate-900/90 backdrop-blur-md px-3 py-1.5 rounded-lg text-xs font-mono text-emerald-400 border border-emerald-500/30 flex items-center gap-2 shadow-lg">
        <span className="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-ping"></span>
        YOLO11 INFERENCE ● LIVE TELEMETRY SYNCED
      </div>

      {metrics.counterflow && (
        <div className="absolute bottom-12 left-1/2 -translate-x-1/2 bg-red-600/90 backdrop-blur-md px-4 py-1.5 rounded-xl text-xs font-mono text-white border border-red-400 shadow-2xl flex items-center gap-2 animate-bounce">
          ⚠️ WARNING: OPPOSING FLOW VECTOR DISPARITY DETECTED
        </div>
      )}

      <div className="absolute bottom-3 left-3 bg-slate-900/85 backdrop-blur-md px-3 py-1.5 rounded-lg text-xs font-mono text-slate-300 border border-slate-700/50 flex items-center gap-2">
        <span>Sector 4 Concourse</span>
        <span className="text-slate-500">|</span>
        <span>Zone Occupancy: <strong className={isHigh ? "text-red-400" : "text-emerald-400"}>{metrics.occupancy_pct}%</strong></span>
      </div>
    </div>
  );
}

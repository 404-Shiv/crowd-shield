import { useState, useEffect, useRef } from 'react';

export function useWebSocket(url) {
  const [state, setState] = useState({
    stage: "STAGE_1_NORMAL",
    stage_name: "Normal Operations",
    metrics: {
      person_count: 4,
      density: 0.4,
      occupancy_pct: 22.0,
      avg_speed: 1.25,
      counterflow: false
    },
    risk: {
      score: 15,
      level: "LOW",
      reasons: ["Normal flow parameters maintained"],
      recommended_action: "Continue Active Monitoring"
    },
    ai_explanation: "All crowd metrics remain within safe baseline operating thresholds. Continuous visual and telemetry monitoring active.",
    action_status: "NONE",
    active_incident_id: null,
    latest_report: null
  });

  const [connected, setConnected] = useState(false);
  const socketRef = useRef(null);

  useEffect(() => {
    let ws;
    const connect = () => {
      ws = new WebSocket(url);
      socketRef.current = ws;

      ws.onopen = () => {
        setConnected(true);
        console.log("WebSocket Connected");
      };

      ws.onmessage = (event) => {
        try {
          const msg = JSON.parse(event.data);
          if (msg.type === "STATE_UPDATE" && msg.data) {
            setState(msg.data);
          }
        } catch (e) {
          console.error("WS Parse error", e);
        }
      };

      ws.onclose = () => {
        setConnected(false);
        setTimeout(connect, 3000);
      };

      ws.onerror = (err) => {
        console.error("WS error", err);
        ws.close();
      };
    };

    connect();

    return () => {
      if (ws) ws.close();
    };
  }, [url]);

  return { state, connected };
}

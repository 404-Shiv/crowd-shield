import asyncio
import json
import uuid
from datetime import datetime
from typing import List, Dict, Any
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from database import init_db, get_db_connection
from risk_engine import evaluate_risk
from gemini_service import explain_recommendation, generate_incident_report
from safe_route import calculate_safest_route

app = FastAPI(title="CrowdShield 2.0 Backend", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

current_state = {
    "stage": "STAGE_1_NORMAL",
    "stage_name": "Normal Operations",
    "metrics": {
        "person_count": 4,
        "density": 0.4,
        "occupancy_pct": 22.0,
        "avg_speed": 1.25,
        "counterflow": False
    },
    "risk": {
        "score": 15,
        "level": "LOW",
        "reasons": ["Normal flow parameters maintained"],
        "recommended_action": "Continue Active Monitoring"
    },
    "safe_route": {
        "path": ["Main_Gate_A", "Zone_A_Concourse", "Exit_D_Emergency"],
        "path_display": "Main Gate A ➔ Zone A Concourse ➔ Exit D Emergency",
        "is_rerouted": False,
        "primary_exit": "Exit Gate D",
        "estimated_time_mins": 1.2,
        "route_status": "STANDARD PATH"
    },
    "ai_explanation": "All crowd metrics remain within safe baseline operating thresholds. Continuous visual and telemetry monitoring active.",
    "action_status": "NONE",
    "active_incident_id": None,
    "latest_report": None,
    "demo_lock": False
}

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        await websocket.send_json({"type": "STATE_UPDATE", "data": current_state})

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in list(self.active_connections):
            try:
                await connection.send_json(message)
            except Exception:
                self.disconnect(connection)

manager = ConnectionManager()

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/")
def root():
    return {"status": "online", "app": "CrowdShield 2.0 API"}

@app.get("/api/current-state")
def get_current_state():
    return current_state

@app.get("/api/safe-route")
def get_safe_route():
    return current_state["safe_route"]

@app.websocket("/ws/telemetry")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.post("/api/telemetry")
async def receive_telemetry(metrics: Dict[str, Any]):
    global current_state
    
    # Allow real-time telemetry to override demo sequence
    if current_state.get("demo_lock", False):
        current_state["demo_lock"] = False
        
    risk_data = evaluate_risk(metrics)
    current_state["metrics"] = risk_data["metrics"]
    current_state["risk"] = {
        "score": risk_data["score"],
        "level": risk_data["level"],
        "reasons": risk_data["reasons"],
        "recommended_action": risk_data["recommended_action"]
    }
    
    # Calculate Graph-based Safe Route
    route_data = calculate_safest_route({
        "occupancy_pct": metrics.get("occupancy_pct", 20.0),
        "risk_level": risk_data["level"]
    })
    current_state["safe_route"] = route_data
    
    if risk_data["level"] in ["HIGH", "CRITICAL"] and current_state["action_status"] == "NONE":
        current_state["action_status"] = "PROPOSED"
        current_state["ai_explanation"] = explain_recommendation(risk_data)
        
        if not current_state["active_incident_id"]:
            inc_id = f"inc_{uuid.uuid4().hex[:8]}"
            current_state["active_incident_id"] = inc_id
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO incidents (id, camera_id, start_time, status, peak_risk_level) VALUES (?, ?, ?, ?, ?)",
                (inc_id, "cam_main", datetime.now().strftime("%H:%M:%S"), "active", risk_data["level"])
            )
            conn.commit()
            conn.close()

    await manager.broadcast({"type": "STATE_UPDATE", "data": current_state})
    return {"status": "ok"}

@app.post("/api/approve-action")
async def approve_action():
    global current_state
    current_state["action_status"] = "APPROVED"
    
    if current_state["active_incident_id"]:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE incidents SET action_taken = ? WHERE id = ?",
            (current_state["risk"]["recommended_action"], current_state["active_incident_id"])
        )
        conn.commit()
        conn.close()

    await manager.broadcast({"type": "STATE_UPDATE", "data": current_state})
    return {"status": "approved", "action": current_state["risk"]["recommended_action"]}

@app.post("/api/complete-task")
async def complete_task():
    global current_state
    current_state["action_status"] = "COMPLETED"
    current_state["metrics"] = {
        "person_count": 5,
        "density": 0.8,
        "occupancy_pct": 28.5,
        "avg_speed": 1.1,
        "counterflow": False
    }
    current_state["risk"] = {
        "score": 15,
        "level": "LOW",
        "reasons": ["Crowd successfully dispersed following Exit Corridor D opening"],
        "recommended_action": "Maintain Standard Operations"
    }
    current_state["safe_route"] = calculate_safest_route({"occupancy_pct": 28.5, "risk_level": "LOW"})
    current_state["stage_name"] = "Crowd Dispersing (Post-Action)"
    
    await manager.broadcast({"type": "STATE_UPDATE", "data": current_state})
    return {"status": "completed"}

@app.post("/api/resolve-incident")
async def resolve_incident():
    global current_state
    current_state["demo_lock"] = False
    inc_id = current_state["active_incident_id"] or f"inc_{uuid.uuid4().hex[:8]}"
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM incidents WHERE id = ?", (inc_id,))
    row = cursor.fetchone()
    
    inc_info = {
        "start_time": row["start_time"] if row else datetime.now().strftime("%H:%M:%S"),
        "peak_risk_level": row["peak_risk_level"] if row else "HIGH",
        "action_taken": row["action_taken"] if row else current_state["risk"]["recommended_action"]
    }
    
    report_data = generate_incident_report(inc_info)
    report_id = f"rep_{uuid.uuid4().hex[:8]}"
    
    cursor.execute(
        "INSERT INTO reports (id, incident_id, summary, cause, action_taken, outcome, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (report_id, inc_id, report_data["summary"], report_data["cause"], report_data["action_taken"], report_data["outcome"], datetime.now().isoformat())
    )
    cursor.execute("UPDATE incidents SET status = 'resolved', end_time = ? WHERE id = ?", (datetime.now().strftime("%H:%M:%S"), inc_id))
    conn.commit()
    conn.close()
    
    current_state["latest_report"] = report_data
    current_state["action_status"] = "RESOLVED"
    current_state["active_incident_id"] = None
    
    await manager.broadcast({"type": "STATE_UPDATE", "data": current_state})
    return {"status": "resolved", "report": report_data}

@app.post("/api/demo/start")
async def start_demo_workflow():
    asyncio.create_task(run_demo_sequence())
    return {"status": "demo_started"}

async def run_demo_sequence():
    global current_state
    current_state["demo_lock"] = True
    current_state["action_status"] = "NONE"
    
    stages = [
        ("STAGE_1_NORMAL", "Normal Operations", 4, 0.4, 22.0, 1.25, False, "LOW", 15),
        ("STAGE_2_INCREASE", "Crowd Density Gathering", 6, 2.2, 58.0, 0.85, False, "MODERATE", 45),
        ("STAGE_3_COUNTERFLOW", "Bottleneck & Counterflow Detected", 8, 3.8, 78.0, 0.45, True, "HIGH", 75),
        ("STAGE_4_CRITICAL", "High Stampede Risk Spike", 11, 4.8, 88.5, 0.22, True, "CRITICAL", 92),
    ]
    
    for stage_id, stage_name, count, dens, occ, spd, cf, risk_lvl, score in stages:
        current_state["stage"] = stage_id
        current_state["stage_name"] = stage_name
        
        metrics = {
            "person_count": count,
            "density": dens,
            "occupancy_pct": occ,
            "avg_speed": spd,
            "counterflow": cf
        }
        
        risk_data = evaluate_risk(metrics)
        current_state["metrics"] = risk_data["metrics"]
        current_state["risk"] = {
            "score": risk_data["score"],
            "level": risk_data["level"],
            "reasons": risk_data["reasons"],
            "recommended_action": risk_data["recommended_action"]
        }
        
        # Calculate Graph-based Safe Route dynamically per stage
        current_state["safe_route"] = calculate_safest_route({
            "occupancy_pct": occ,
            "risk_level": risk_lvl
        })
        
        if risk_lvl in ["HIGH", "CRITICAL"]:
            current_state["action_status"] = "PROPOSED"
            current_state["ai_explanation"] = explain_recommendation(risk_data)
            
            if not current_state["active_incident_id"]:
                inc_id = f"inc_{uuid.uuid4().hex[:8]}"
                current_state["active_incident_id"] = inc_id
                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO incidents (id, camera_id, start_time, status, peak_risk_level) VALUES (?, ?, ?, ?, ?)",
                    (inc_id, "cam_main", datetime.now().strftime("%H:%M:%S"), "active", risk_lvl)
                )
                conn.commit()
                conn.close()

        await manager.broadcast({"type": "STATE_UPDATE", "data": current_state})
        await asyncio.sleep(4.5)

    current_state["demo_lock"] = False

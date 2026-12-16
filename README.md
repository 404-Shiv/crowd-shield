# 🛡️ CrowdShield 2.0 — AI-Powered Proactive Crowd Safety & Decision Support System

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-6.0-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev/)
[![YOLO11](https://img.shields.io/badge/YOLO11-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)](https://docs.ultralytics.com/)
[![NetworkX](https://img.shields.io/badge/NetworkX-Graph_Routing-FF6F00?style=for-the-badge&logo=networkx&logoColor=white)](https://networkx.org/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-1.5_Flash-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-4.0-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)

---

## 📌 Overview

**CrowdShield 2.0** is an intelligent, real-time public safety platform engineered for high-density environments (stadiums, transit hubs, concerts, religious gatherings, and festivals). It transforms standard CCTV camera infrastructure into an active, automated crowd intelligence and stampede prevention system.

By uniting **YOLO11 computer vision tracking**, **dynamic NetworkX graph safe-routing**, **multi-factor deterministic risk scoring**, and **Google Gemini AI decision support**, CrowdShield detects bottlenecks before they turn dangerous, calculates safe evacuation bypasses, dispatches tactical instructions to security units, and provides citizens with live navigation.

---

## 🚀 Key Features

### 👁️ 1. Computer Vision & Crowd Telemetry (`vision/`)
- **YOLO11 Person Tracking**: Real-time person detection, unique trajectory persistence, and velocity tracking using Ultralytics YOLO11 on benchmark CCTV footage (**PETS 2009 Dataset**).
- **5-Metric Real-Time Extraction**:
  1. **Person Count**: Real-time count of individuals inside designated venue zones.
  2. **Crowd Density ($p/m^2$)**: Real-time crowd compression calculation per square meter.
  3. **Zone Occupancy (%)**: Capacity saturation tracking relative to maximum zone threshold.
  4. **Average Velocity ($m/s$)**: Flow speed monitoring to detect crowd stagnation / slowdowns.
  5. **Opposing Flow (Counterflow) Detection**: Heading vector angle histogram analysis that flags conflicting traffic streams before dangerous bottlenecks compress.

### 🧠 2. Real-Time Decision Support Engine (`backend/`)
- **Deterministic 4-Tier Risk Assessment**: Evaluates occupancy, density, speed deceleration, and counterflow into an objective score (0–100) and severity level (**LOW**, **MODERATE**, **HIGH**, **CRITICAL**).
- **NetworkX Dijkstra Safe Evacuation Engine**: Graph algorithm that dynamically weights walking paths. When a zone becomes congested or reaches high risk, the engine automatically penalizes that segment and recalculates optimal safe bypass routes to emergency exits.
- **Google Gemini 1.5 AI Integration**:
  - *Operational Explanations*: Generates concise, natural language rationale for recommended security actions.
  - *After-Action Incident Reports*: Formulates structured 4-part post-incident audit summaries (Executive Summary, Root Cause Analysis, Actions Executed, Final Outcome).
  - *Built-in Fallback*: If no API key is provided, CrowdShield automatically uses built-in rule templates.
- **SQLite Database**: Persists camera feeds, monitored zones, active incidents, and post-action reports.
- **WebSocket Broadcast**: Live bi-directional state synchronization between computer vision, backend, and web clients.

### 💻 3. Role-Based Responsive Frontend (`frontend/`)
- **Command Center Dashboard**: Live 5-metric HUD, live YOLO CCTV video stream, risk gauge, risk factor breakdown, Gemini AI explanations, and one-click officer approval workflow.
- **Citizen Navigation PWA**: Mobile view for attendees showing venue safety status, current GPS sector, and dynamic graph-calculated evacuation routes avoiding congested areas.
- **Security Response Officer PWA**: Tactical unit interface displaying assigned dispatch tasks (e.g. *Open Exit Corridor D*), GPS sector markers, and one-tap task completion.
- **Interactive Demo Simulator**: 4-stage automated simulation workflow (Normal ➔ Gathering ➔ Bottleneck/Counterflow ➔ Critical Spike) allowing full interactive testing without needing physical CCTV feeds.

---

## 🏗️ System Architecture

```
                                  ┌────────────────────────────────────────┐
                                  │      PETS 2009 CCTV Video Feed         │
                                  └───────────────────┬────────────────────┘
                                                      │
                                                      ▼
                                  ┌────────────────────────────────────────┐
                                  │     Computer Vision Engine (YOLO11)    │
                                  │   - Person Detection & Trajectories    │
                                  │   - Density & Counterflow Analysis     │
                                  └───────────────────┬────────────────────┘
                                                      │ HTTP POST Telemetry (Port 8001)
                                                      ▼
                                  ┌────────────────────────────────────────┐
                                  │         FastAPI Backend (Port 8000)    │
                                  │   - 4-Tier Deterministic Risk Engine   │
                                  │   - NetworkX Dijkstra Safe Route Engine│
                                  │   - Google Gemini AI (LLM Reasoning)   │
                                  │   - SQLite Persistence Layer           │
                                  └───────────────────┬────────────────────┘
                                                      │ WebSocket (/ws/telemetry)
                        ┌─────────────────────────────┼─────────────────────────────┐
                        ▼                             ▼                             ▼
         ┌─────────────────────────────┐┌───────────────────────────┐┌───────────────────────────┐
         │  Command Center Dashboard   ││   Citizen Navigation PWA  ││ Security Response PWA     │
         │  - 5-Metric Telemetry HUD   ││   - Congestion Warnings   ││ - Tactical Dispatch       │
         │  - YOLO Annotated CCTV Stream││   - Dynamic Safe Bypass   ││ - Action Confirmation    │
         │  - Gemini Incident Audits   ││   - Live GPS Sector       ││ - Response Unit Sync     │
         └─────────────────────────────┘└───────────────────────────┘└───────────────────────────┘
```

---

## 📂 Project Structure

```text
crowdshield/
├── backend/                        # FastAPI Backend & Intelligence Services
│   ├── database.py                 # SQLite schema, cameras, zones, and reports
│   ├── gemini_service.py           # Google Gemini 1.5 Flash AI explanations & reports
│   ├── main.py                     # FastAPI server, WebSockets, REST endpoints, demo sequence
│   ├── requirements.txt            # Backend Python dependencies
│   ├── risk_engine.py              # Deterministic multi-factor crowd risk scoring
│   ├── safe_route.py               # NetworkX Dijkstra safe evacuation routing engine
│   └── .env.example                # Backend environment variable template
├── datasets/                       # Benchmark Datasets
│   └── Crowd_PETS09/               # Benchmark PETS 2009 multi-camera crowd sequence (S2/L1)
├── data/                           # Data storage
│   └── crowdshield.db              # SQLite application database
├── frontend/                       # React 19 + Vite + TailwindCSS Web Application
│   ├── public/                     # Public assets & pre-rendered benchmark video
│   │   ├── crowd_cctv.mp4          # Video source for YOLO inference
│   │   └── favicon.svg
│   ├── src/
│   │   ├── components/
│   │   │   ├── CCTVCanvas.jsx      # Live video stream renderer with HUD overlay
│   │   │   ├── CitizenPWA.jsx      # Mobile attendee navigation interface
│   │   │   ├── CommandCenter.jsx   # Command center dashboard & decision support panel
│   │   │   ├── IncidentReportModal.jsx # Gemini 4-part audit report modal
│   │   │   └── SecurityPWA.jsx     # Security officer tactical response interface
│   │   ├── App.jsx                 # Main application shell, tabs, & demo controller
│   │   ├── main.jsx                # Application root
│   │   └── useWebSocket.js         # WebSocket real-time state synchronization hook
│   ├── package.json                # Frontend dependencies
│   └── vite.config.js              # Vite configuration
├── vision/                         # Computer Vision & Deep Learning Module
│   ├── analytics.py                # CrowdAnalyticsEngine (density, velocity, counterflow)
│   ├── live_yolo.py                # FastAPI microservice streaming live YOLO11 detections
│   ├── pipeline.py                 # Simulated streaming generator
│   ├── process_pets09.py           # Dataset frame converter utility
│   ├── requirements.txt            # Vision module dependencies
│   ├── run_yolo_pets09.py          # Batch YOLO11 processor on PETS 2009 dataset
│   ├── yolo11n.pt                  # Pretrained YOLO11 Nano weights
│   └── yolo11s.pt                  # Pretrained YOLO11 Small weights (active)
├── .env.example                    # Global environment configuration template
├── .gitignore                      # Git ignore rules for clean repository state
└── README.md                       # Comprehensive project documentation
```

---

## ⚡ Quickstart Guide (Run on Your Laptop)

Follow these simple steps to get CrowdShield running locally on Windows, macOS, or Linux.

### 📋 Prerequisites
- **Python 3.10+** ([Download Python](https://www.python.org/downloads/))
- **Node.js 18+** ([Download Node.js](https://nodejs.org/))
- **Git**

---

### Step 1: Clone the Repository

```bash
git clone https://github.com/prithish47/crowd-shield.git
cd crowd-shield
```

---

### Step 2: Set Up & Start the Backend

Open a terminal in the project root:

```bash
# 1. Navigate to backend
cd backend

# 2. (Optional) Create and activate a virtual environment
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate

# 3. Install backend dependencies
pip install -r requirements.txt

# 4. (Optional) Configure Gemini API Key
# If you have a Gemini API key, copy .env.example to .env and paste your key.
# If you skip this, CrowdShield will automatically use built-in rule templates!
cp .env.example .env

# 5. Initialize the database and start the FastAPI backend
python database.py
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

> 🟢 **Backend will be live at:** [http://localhost:8000](http://localhost:8000)  
> 📖 **Interactive Swagger API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

---

### Step 3: Set Up & Start the Frontend

Open a **second terminal**:

```bash
# 1. Navigate to frontend
cd frontend

# 2. Install npm dependencies
npm install

# 3. Start Vite development server
npm run dev
```

> 🌐 **Frontend UI will be live at:** [http://localhost:5173](http://localhost:5173)

---

### Step 4: Start the Live YOLO11 Vision Service

Open a **third terminal**:

```bash
# 1. Navigate to vision
cd vision

# 2. Activate virtual environment (if used)
# On Windows: ..\backend\venv\Scripts\activate
# On macOS/Linux: source ../backend/venv/bin/activate

# 3. Install vision dependencies
pip install -r requirements.txt

# 4. Start the YOLO11 live video inference service
python live_yolo.py
```

> 🎥 **Vision Stream will be live at:** [http://localhost:8001/video_feed](http://localhost:8001/video_feed)  
> *The vision engine will automatically load `yolo11s.pt` and begin running person detection on the included PETS 2009 footage.*

---

## 🎬 How to Run the Interactive Demo Workflow

You can experience the complete incident lifecycle right from your browser:

1. Open **[http://localhost:5173](http://localhost:5173)** in your browser.
2. Click the green **`▶ Run Live Demo Workflow`** button in the top right.
3. Observe the automated 4-stage progression:
   - **Stage 1 (Normal Operations)**: Low density, standard routing.
   - **Stage 2 (Crowd Gathering)**: Density increases, moderate risk warning.
   - **Stage 3 (Bottleneck & Counterflow)**: Opposing flow disparity detected, risk escalates to **HIGH**, safe route automatically bypasses Zone A.
   - **Stage 4 (Critical Stampede Risk)**: Stampede risk spikes to **CRITICAL (92/100)**. Decision support recommends *Open Exit Corridor D*.
4. **Command Approval**: Click **`Officer Approve Recommendation`** in the Command Center.
5. **Tactical Dispatch**: Switch to the **Security PWA** tab to see the assigned unit receive the dispatch. Click **`Mark Task Completed`**.
6. **AI Incident Resolution**: Click **`Resolve Incident & Generate Gemini Report`** to generate and view the formal 4-part after-action incident audit................................

---

## ⚙️ Environment Variables

| Variable | Required | Default | Description |
| :--- | :---: | :---: | :--- |
| `GEMINI_API_KEY` | Optional | `""` | Google Gemini API key for dynamic explanations & incident report generation. If omitted, built-in rule templates are used. |
| `PORT` | Optional | `8000` | Port for the FastAPI backend server. |
| `VISION_PORT` | Optional | `8001` | Port for the YOLO11 video streaming microservice. |

---

## 📊 Benchmark Dataset

CrowdShield includes benchmark sequences from the **PETS 2009 (Performance Evaluation of Tracking and Surveillance)** dataset:
- **Sequence**: `Crowd_PETS09 / S2 / L1 / Time_12-34 / View_001`
- **Location**: `datasets/Crowd_PETS09/`
- **Application**: Ground-truth multi-person movement and dense crowd flow evaluation.
- **Conversion Utility**: Run `python vision/process_pets09.py` or `python vision/run_yolo_pets09.py` to regenerate annotated clips.

---

## 🛠️ API & WebSocket Reference

- **`GET /api/current-state`**: Fetch current global telemetry, risk metrics, and active recommendations.
- **`GET /api/safe-route`**: Fetch current NetworkX Dijkstra calculated safe route.
- **`POST /api/telemetry`**: Ingest real-time metrics from the vision engine.
- **`POST /api/approve-action`**: Officer approval of recommended tactical intervention.
- **`POST /api/complete-task`**: Security unit completion of dispatched corridor task.
- **`POST /api/resolve-incident`**: Resolve active incident and generate after-action audit report.
- **`POST /api/demo/start`**: Trigger automated 4-stage demo workflow.
- **`WS /ws/telemetry`**: Bi-directional WebSocket endpoint for instantaneous real-time UI state synchronization.

---

## 📄 License

This project is licensed under the Mozilla Public License 2.0 (MPL-2.0). See [LICENSE](LICENSE) for details.

---

<div align="center">
  <sub>Built with ❤️ for public safety and proactive crowd intelligence.</sub>
</div>

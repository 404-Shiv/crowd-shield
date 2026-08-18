import os
import cv2
import json
import time
import requests
import asyncio
import numpy as np
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
from analytics import CrowdAnalyticsEngine

app = FastAPI(title="CrowdShield Vision Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VISION_DIR = os.path.dirname(os.path.abspath(__file__))
TELEMETRY_URL = "http://localhost:8000/api/telemetry"
VIDEO_PATH = os.path.join(BASE_DIR, "frontend", "public", "crowd_cctv.mp4")

print("Loading YOLO11 model...")
model_path = os.path.join(VISION_DIR, "yolo11s.pt")
model = YOLO(model_path if os.path.exists(model_path) else "yolo11s.pt")
analytics = CrowdAnalyticsEngine(zone_capacity=20, zone_area_m2=30.0)

def generate_frames():
    
    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        print(f"Error: Could not open video at {VIDEO_PATH}")
        return

    track_history = {}
    
    try:
        while True:
            success, frame = cap.read()
            if not success:
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue
                
            results = model.track(frame, persist=True, classes=[0], verbose=False)
            annotated_frame = frame.copy()
            
            pts = np.array([[120, 80], [680, 80], [620, 480], [180, 480]], np.int32)
            pts = pts.reshape((-1, 1, 2))
            cv2.polylines(annotated_frame, [pts], True, (0, 255, 0), 2)
            
            person_count = 0
            tracks_for_analytics = []
            
            if results and len(results) > 0 and results[0].boxes is not None:
                boxes = results[0].boxes
                person_count = len(boxes)
                
                for box in boxes:
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    conf = float(box.conf[0])
                    t_id = int(box.id[0]) if box.id is not None else 0
                    
                    tracks_for_analytics.append({
                        "track_id": t_id,
                        "bbox": [x1, y1, x2, y2]
                    })

                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 128), 2)
                    label = f"Person #{t_id} {int(conf*100)}%"
                    cv2.rectangle(annotated_frame, (x1, y1 - 20), (x1 + len(label)*9, y1), (0, 255, 128), -1)
                    cv2.putText(annotated_frame, label, (x1 + 2, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1, cv2.LINE_AA)

                    center = (int((x1 + x2)/2), int((y1 + y2)/2))
                    if t_id not in track_history:
                        track_history[t_id] = []
                    track_history[t_id].append(center)
                    if len(track_history[t_id]) > 15:
                        track_history[t_id].pop(0)

                    for t_idx in range(1, len(track_history[t_id])):
                        cv2.line(annotated_frame, track_history[t_id][t_idx - 1], track_history[t_id][t_idx], (0, 200, 255), 2)

            metrics = analytics.process_tracks(tracks_for_analytics)
            metrics["person_count"] = person_count
            
            cv2.putText(annotated_frame, f"YOLO11 PERSON DETECTION | COUNT: {person_count}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(annotated_frame, "LIVE CAMERA FEED", (20, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

            ret, buffer = cv2.imencode('.jpg', annotated_frame)
            frame_bytes = buffer.tobytes()
            
            try:
                requests.post(TELEMETRY_URL, json=metrics, timeout=0.1)
            except Exception:
                pass
                
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

            time.sleep(0.06)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Generator error: {e}")

@app.get("/video_feed")
def video_feed():
    return StreamingResponse(generate_frames(), media_type="multipart/x-mixed-replace; boundary=frame")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

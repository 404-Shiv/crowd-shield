import time
import json
import random
import urllib.request
from analytics import CrowdAnalyticsEngine

def run_vision_simulated_stream(api_url: str = "http://localhost:8000/api/telemetry"):
    """
    Stand-alone vision stream producer. Processes frames and emits metrics to Backend.
    """
    analytics = CrowdAnalyticsEngine(zone_capacity=150, zone_area_m2=30.0)
    print(f"[Vision Engine] Starting stream processing -> sending to {api_url}")
    
    track_ids = list(range(1, 30))
    
    while True:
        # Simulate tracking bounding boxes moving through zone
        simulated_tracks = []
        for tid in track_ids:
            x1 = random.randint(10, 800)
            y1 = random.randint(10, 500)
            simulated_tracks.append({
                "track_id": tid,
                "bbox": [x1, y1, x1 + 30, y1 + 60]
            })
            
        metrics = analytics.process_tracks(simulated_tracks)
        
        try:
            req = urllib.request.Request(
                api_url,
                data=json.dumps(metrics).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )
            urllib.request.urlopen(req, timeout=2)
            print(f"[Vision Engine] Sent telemetry: Count={metrics['person_count']}, Occupancy={metrics['occupancy_pct']}%, Counterflow={metrics['counterflow']}")
        except Exception as e:
            print(f"[Vision Engine] Telemetry send error (is backend running?): {e}")
            
        time.sleep(2)

if __name__ == "__main__":
    run_vision_simulated_stream()

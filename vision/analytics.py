import math
import numpy as np
from typing import List, Dict, Any

class CrowdAnalyticsEngine:
    def __init__(self, zone_capacity: int = 150, zone_area_m2: float = 30.0):
        self.zone_capacity = zone_capacity
        self.zone_area_m2 = zone_area_m2
        self.prev_tracks: Dict[int, tuple] = {} # track_id -> (x, y)

    def process_tracks(self, tracks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Input tracks: list of dicts with {"track_id": int, "bbox": [x1, y1, x2, y2]}
        Returns computed Crowd Analytics.
        """
        person_count = len(tracks)
        occupancy_pct = (person_count / self.zone_capacity) * 100.0
        density = person_count / self.zone_area_m2
        
        speeds = []
        headings = []
        current_tracks = {}
        
        for tr in tracks:
            t_id = tr["track_id"]
            bbox = tr["bbox"]
            cx = (bbox[0] + bbox[2]) / 2.0
            cy = (bbox[1] + bbox[3]) / 2.0
            current_tracks[t_id] = (cx, cy)
            
            if t_id in self.prev_tracks:
                px, py = self.prev_tracks[t_id]
                dx = cx - px
                dy = cy - py
                dist = math.sqrt(dx*dx + dy*dy)
                speed = dist * 0.05 # scale to approx m/s
                speeds.append(speed)
                
                if dist > 1.0:
                    angle = math.atan2(dy, dx)
                    headings.append(angle)
                    
        self.prev_tracks = current_tracks
        
        avg_speed = float(np.mean(speeds)) if speeds else 1.2
        
        # Counterflow detection: calculate variance of headings
        counterflow = False
        if len(headings) >= 4:
            # Check if there are two dominant opposing directions (diff near pi)
            angles = np.array(headings)
            hist, _ = np.histogram(angles, bins=4, range=(-np.pi, np.pi))
            # If two non-adjacent bins have significant count -> counterflow
            if (hist[0] > 1 and hist[2] > 1) or (hist[1] > 1 and hist[3] > 1):
                counterflow = True

        return {
            "person_count": person_count,
            "density": round(density, 2),
            "occupancy_pct": min(100.0, round(occupancy_pct, 1)),
            "avg_speed": round(avg_speed, 2),
            "counterflow": counterflow
        }

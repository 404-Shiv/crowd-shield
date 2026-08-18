from typing import Dict, Any, List

def evaluate_risk(metrics: Dict[str, Any]) -> Dict[str, Any]:
    """
    Evaluates crowd metrics deterministically into a Risk Score, Level, Reasons, and Recommended Action.
    
    Metrics expected:
    - person_count: int
    - density: float (people/m²)
    - occupancy_pct: float (0 - 100%)
    - avg_speed: float (m/s)
    - counterflow: bool
    """
    person_count = metrics.get("person_count", 0)
    density = metrics.get("density", 0.0)
    occupancy_pct = metrics.get("occupancy_pct", 0.0)
    avg_speed = metrics.get("avg_speed", 1.2)
    counterflow = metrics.get("counterflow", False)
    
    reasons: List[str] = []
    score = 0
    
    # 1. Occupancy Contribution (max 40 pts)
    if occupancy_pct > 85:
        score += 40
        reasons.append(f"Critical Zone Occupancy ({occupancy_pct:.1f}%)")
    elif occupancy_pct > 65:
        score += 25
        reasons.append(f"High Zone Occupancy ({occupancy_pct:.1f}%)")
    elif occupancy_pct > 45:
        score += 12
    
    # 2. Density Contribution (max 25 pts)
    if density > 3.5:
        score += 25
        reasons.append(f"Severe Crowd Density ({density:.2f} p/m²)")
    elif density > 2.0:
        score += 15
        reasons.append(f"Elevated Density ({density:.2f} p/m²)")
        
    # 3. Speed Deceleration Contribution (max 20 pts)
    if avg_speed < 0.4:
        score += 20
        reasons.append(f"Crowd Motion Stagnation ({avg_speed:.2f} m/s)")
    elif avg_speed < 0.8:
        score += 10
        reasons.append(f"Reduced Crowd Velocity ({avg_speed:.2f} m/s)")
        
    # 4. Counterflow Contribution (max 15 pts)
    if counterflow:
        score += 15
        reasons.append("Opposing Flow Pattern (Counterflow Detected)")
        
    score = min(100, max(0, score))
    
    if score >= 80:
        risk_level = "CRITICAL"
        recommended_action = "Open Exit Corridor D & Deploy Response Team"
    elif score >= 60:
        risk_level = "HIGH"
        recommended_action = "Open Exit Corridor D to Relieve Pressure"
    elif score >= 35:
        risk_level = "MODERATE"
        recommended_action = "Broadcast Citizen Route Advisory to Avoid Zone A"
    else:
        risk_level = "LOW"
        recommended_action = "Continue Active Monitoring"
        
    if not reasons:
        reasons = ["Normal flow parameters maintained"]
        
    return {
        "score": score,
        "level": risk_level,
        "reasons": reasons,
        "recommended_action": recommended_action,
        "metrics": {
            "person_count": person_count,
            "density": round(density, 2),
            "occupancy_pct": round(occupancy_pct, 1),
            "avg_speed": round(avg_speed, 2),
            "counterflow": counterflow
        }
    }

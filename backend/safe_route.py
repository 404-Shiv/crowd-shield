import networkx as nx
from typing import Dict, Any, List

def calculate_safest_route(zone_metrics: Dict[str, Any]) -> Dict[str, Any]:
    """
    Module 6: Safe Route Engine using NetworkX graph algorithm.
    Calculates the safest evacuation path (penalizing high density/risk zones)
    rather than simply the shortest distance path.
    """
    G = nx.DiGraph()
    
    # Extract current risk/occupancy penalty for Zone A
    zone_a_occupancy = zone_metrics.get("occupancy_pct", 20.0)
    risk_level = zone_metrics.get("risk_level", "LOW")
    
    # Weight penalties based on congestion & risk
    zone_a_weight = 10.0 + (zone_a_occupancy * 0.5)
    if risk_level in ["HIGH", "CRITICAL"]:
        zone_a_weight += 50.0 # High penalty forces rerouting around Zone A
        
    # Venue Graph Nodes: Gate_A, Zone_A_Concourse, Corridor_B, Exit_D_Emergency, Gate_C
    G.add_edge("Main_Gate_A", "Zone_A_Concourse", distance=20, weight=zone_a_weight)
    G.add_edge("Zone_A_Concourse", "Corridor_B", distance=15, weight=10.0)
    G.add_edge("Main_Gate_A", "Bypass_Corridor_C", distance=30, weight=5.0) # Clear bypass
    G.add_edge("Bypass_Corridor_C", "Exit_D_Emergency", distance=25, weight=5.0)
    G.add_edge("Corridor_B", "Exit_D_Emergency", distance=10, weight=5.0)
    
    try:
        # Calculate safest path using Dijkstra weighted by risk & congestion
        path = nx.dijkstra_path(G, "Main_Gate_A", "Exit_D_Emergency", weight="weight")
        path_length = nx.dijkstra_path_length(G, "Main_Gate_A", "Exit_D_Emergency", weight="weight")
        
        is_rerouted = "Bypass_Corridor_C" in path
        
        return {
            "path": path,
            "path_display": " ➔ ".join([p.replace("_", " ") for p in path]),
            "is_rerouted": is_rerouted,
            "primary_exit": "Exit Gate D (Emergency Relief)",
            "estimated_time_mins": round(path_length / 20.0, 1),
            "route_status": "AVOID ZONE A (REROUTED)" if is_rerouted else "STANDARD PATH"
        }
    except Exception as e:
        return {
            "path": ["Main_Gate_A", "Bypass_Corridor_C", "Exit_D_Emergency"],
            "path_display": "Main Gate A ➔ Bypass Corridor C ➔ Exit D Emergency",
            "is_rerouted": True,
            "primary_exit": "Exit Gate D",
            "estimated_time_mins": 2.5,
            "route_status": "SAFE BYPASS ACTIVE"
        }

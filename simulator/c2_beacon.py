import json
from datetime import datetime

def beacon_c2(locked_count):
    payload = {
        "victim_id": "SIM-WIN-VM",
        "timestamp": str(datetime.now()),
        "files_locked": locked_count,
        "status": "active"
    }
    # Logs locally to simulate network indicator generation
    with open("logs/simulation_log.txt", "a") as log:
        log.write(f"[C2 BEACON] {json.dumps(payload)}\n")
    print("[SIMULATOR] Simulated C2 heartbeat beacon written to log.")
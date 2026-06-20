import json
import os

def extract_iocs():
    iocs = {
        "indicators_of_compromise": {
            "dropped_files": ["README_DECRYPT.txt"],
            "mutated_extension": ".locked",
            "registry_mod": r"HKCU\Software\Microsoft\Windows\CurrentVersion\Run\SimRansomware",
            "malicious_strings": ["sim@forensics.lab", "SIM-2026-XOR"],
            "vss_destruction_cmd": "vssadmin delete shadows /all /quiet"
        }
    }
    os.makedirs("report", exist_ok=True)
    with open("report/iocs.json", "w") as f:
        json.dump(iocs, f, indent=4)
    print("[RECOVERY] IOC json generated in report/ directory.")
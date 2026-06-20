import sys
import os
import json

# Absolute import resolution handling
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from simulator.file_discovery import discover_files
from simulator.file_locker import lock_files
from simulator.ransom_note import drop_ransom_note
from simulator.persistence import simulate_persistence
from simulator.c2_beacon import beacon_c2
from simulator.shadow_copy_sim import clear_shadow_copies

from recovery.file_restorer import restore_files
from recovery.artifact_collector import collect_artifacts
from recovery.ioc_extractor import extract_iocs

MANIFEST_FILE = "logs/encryption_manifest.json"


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py [attack | recover]")
        sys.exit(1)

    mode = sys.argv[1].lower()

    # --- PYINSTALLER PATH FIX ---
    # This block detects if the script is wrapped inside a compiled .exe
    if getattr(sys, 'frozen', False):
        # Running as a compiled executable; use the actual .exe location
        base_dir = os.path.dirname(sys.executable)
    else:
        # Running as a raw python script; use script file location
        base_dir = os.path.dirname(os.path.abspath(__file__))

    # Target directory mapping - pointing precisely to the local workspace folder
    target_workspace = os.path.join(base_dir, "victim_data")
    # ----------------------------

    if mode == "attack":
        print("[*] Launching Ransomware Simulation Phase...")
        if not os.path.exists(target_workspace) or not os.listdir(target_workspace):
            print(f"[-] Directory '{target_workspace}' missing or empty. Populating target data is required.")
            sys.exit(1)

        # Ensure logs directory is created relative to the execution base path
        os.makedirs(os.path.join(base_dir, "logs"), exist_ok=True)

        # Paths for manifest
        manifest_path = os.path.join(base_dir, MANIFEST_FILE)

        # Execution Chain
        discovered = discover_files(target_workspace)
        manifest = lock_files(discovered)

        # Save manifest locally so the recovery phase can precisely undo the chaos
        with open(manifest_path, "w") as f:
            json.dump(manifest, f, indent=4)

        # Get unique parent directories to place ransom notes
        unique_dirs = list(set([os.path.dirname(p) for p in discovered]))
        drop_ransom_note(unique_dirs)

        simulate_persistence()
        beacon_c2(len(discovered))
        clear_shadow_copies()
        print("[+] Simulation finished. Forensics trails are active inside the VM environment.")

    elif mode == "recover":
        print("[*] Launching Analysis & Recovery Engine...")

        manifest_path = os.path.join(base_dir, MANIFEST_FILE)

        # Load restore mapping
        if os.path.exists(manifest_path):
            with open(manifest_path, "r") as f:
                manifest = json.load(f)
            restore_files(manifest)
            try:
                os.remove(manifest_path)
            except OSError:
                pass
        else:
            print("[-] No manifest found. Manual file-carving tools required.")

        # Clear out dropped ransom notes from directories
        for root, _, files in os.walk(target_workspace):
            for file in files:
                if file == "README_DECRYPT.txt":
                    try:
                        os.remove(os.path.join(root, file))
                    except OSError:
                        pass

        # System Cleanups & Auto Artifact extractions
        collect_artifacts()
        extract_iocs()
        print("[+] System cleanup executed and forensic evidence logs dropped.")

    else:
        print("Invalid operational command. Select 'attack' or 'recover'.")


if __name__ == "__main__":
    main()
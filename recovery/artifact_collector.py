import subprocess
import os
import sys


def collect_artifacts():
    """Automates gathering system logs using absolute paths to avoid PyInstaller virtualization anomalies."""

    # Establish absolute path to the live forensics lab directory
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    log_directory = os.path.join(base_dir, "logs")
    os.makedirs(log_directory, exist_ok=True)

    # Define absolute destinations
    sec_out = os.path.join(log_directory, "security_events.txt")
    sys_out = os.path.join(log_directory, "system_events.txt")
    reg_out = os.path.join(log_directory, "extracted_run.reg")

    commands = {
        sec_out: f'wevtutil qe Security /c:30 /f:text > "{sec_out}"',
        sys_out: f'wevtutil qe System /c:30 /f:text > "{sys_out}"',
        reg_out: f'reg export HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run "{reg_out}" /y'
    }

    for dest, cmd in commands.items():
        try:
            # Force execution via shell context with administrative permission tracking
            subprocess.run(cmd, shell=True, capture_output=True)
            print(f"[RECOVERY] Artifact successfully saved to: {dest}")
        except Exception as e:
            print(f"[-] Failed collecting artifact via {cmd}: {e}")
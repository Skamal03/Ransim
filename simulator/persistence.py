import winreg
import os

def simulate_persistence():
    reg_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    reg_name = "SimRansomware"
    dummy_payload = r"C:\Windows\System32\cmd.exe /c echo Forensics Simulation"
    
    # Log it
    log_line = f"[PERSISTENCE] Registry Key: HKCU\\{reg_path}\\{reg_name} -> {dummy_payload}\n"
    with open("logs/simulation_log.txt", "a") as log:
        log.write(log_line)
        
    # Inject it live for registry analysis tools (RegRipper/Registry Explorer)
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, reg_path, 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, reg_name, 0, winreg.REG_SZ, dummy_payload)
        winreg.CloseKey(key)
        print("[SIMULATOR] Real Registry persistence entry dropped.")
    except Exception as e:
        print(f"[-] Registry injection failed: {e}")
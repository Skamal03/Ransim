import os

def drop_ransom_note(target_dirs):
    note = (
        "=== YOUR FILES HAVE BEEN LOCKED ===\n"
        "This is an academic digital forensics simulation.\n"
        "Contact: sim@forensics.lab\n"
        "Recovery ID: SIM-2026-XOR\n"
    )
    for d in target_dirs:
        try:
            with open(os.path.join(d, "README_DECRYPT.txt"), "w") as f:
                f.write(note)
        except Exception:
            pass
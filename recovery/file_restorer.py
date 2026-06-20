import os

XOR_KEY = 0x5A

def restore_files(manifest):
    """Reverses the XOR mutation and renames back to the original filename."""
    for locked_path, original_path in manifest.items():
        if not os.path.exists(locked_path):
            continue
        try:
            # Rename back to original first
            os.rename(locked_path, original_path)
            
            # De-scramble the header bytes
            with open(original_path, "rb+") as f:
                data = bytearray(f.read(1024))
                for i in range(len(data)):
                    data[i] ^= XOR_KEY
                f.seek(0)
                f.write(data)
            print(f"[RECOVERY] Restored: {original_path}")
        except Exception as e:
            print(f"[-] Recovery failed for {locked_path}: {e}")
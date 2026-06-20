import os

TARGET_EXTENSIONS = ['.pdf', '.docx', '.txt', '.jpg', '.xlsx']

def discover_files(root_dir):
    targets = []
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            if any(f.endswith(ext) for ext in TARGET_EXTENSIONS):
                targets.append(os.path.join(dirpath, f))
    return targets
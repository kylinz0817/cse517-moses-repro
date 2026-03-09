import argparse
import json
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path

def get_gpu_info():
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
            stderr=subprocess.DEVNULL
        ).decode("utf-8").strip()
        return out
    except Exception:
        return "GPU info unavailable"

def get_pip_freeze():
    try:
        out = subprocess.check_output([sys.executable, "-m", "pip", "freeze"]).decode("utf-8").splitlines()
        return out
    except Exception:
        return []

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--notes", default="")
    args = parser.parse_args()

    meta = {
        "timestamp": datetime.now().isoformat(),
        "python_version": sys.version,
        "platform": platform.platform(),
        "processor": platform.processor(),
        "gpu_info": get_gpu_info(),
        "notes": args.notes,
        "pip_freeze": get_pip_freeze(),
    }

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, "w") as f:
        json.dump(meta, f, indent=2)

    print(f"Saved metadata to {output}")

if __name__ == "__main__":
    main()

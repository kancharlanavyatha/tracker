"""
Launcher proxy for SELENE Personalized Retraining Pipeline
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET_SCRIPT = ROOT / "backend" / "scripts" / "personalized_retraining_pipeline.py"

if __name__ == "__main__":
    import subprocess
    cmd = [sys.executable, str(TARGET_SCRIPT)] + sys.argv[1:]
    sys.exit(subprocess.call(cmd))

import os
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = BASE_DIR.parent
CLONE_BASE_DIR = os.environ.get("SENTINEL_CLONE_DIR", str(REPO_ROOT / "temp_repos"))
TRIVY_CACHE_DIR = os.environ.get("SENTINEL_TRIVY_CACHE_DIR", str(REPO_ROOT / "temp_repos" / ".trivy_cache"))
CLONE_TIMEOUT = int(os.environ.get("SENTINEL_CLONE_TIMEOUT", "120"))
MAX_REPO_SIZE_MB = int(os.environ.get("SENTINEL_MAX_REPO_SIZE_MB", "500"))
N8N_WEBHOOK_URL = os.environ.get("N8N_WEBHOOK_URL", "")

# Detect venv Scripts folder for locating installed CLI binaries
SENTINEL_VENV_SCRIPTS = os.environ.get("SENTINEL_VENV_SCRIPTS")
if SENTINEL_VENV_SCRIPTS:
    VENV_SCRIPTS = Path(SENTINEL_VENV_SCRIPTS)
else:
    candidate = REPO_ROOT / ".venv" / "Scripts"
    if candidate.exists():
        VENV_SCRIPTS = candidate
    else:
        # fallback to current Python executable's folder
        VENV_SCRIPTS = Path(sys.executable).parent


def cli_path(name: str) -> str:
    """Return path to CLI executable inside detected venv Scripts if present, else the name (to use PATH)."""
    exe_name = name + (".exe" if os.name == "nt" else "")
    candidate = VENV_SCRIPTS / exe_name
    if candidate.exists():
        return str(candidate)
    return name

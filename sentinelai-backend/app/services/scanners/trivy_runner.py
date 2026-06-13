import json
import logging
import os
from app.services.scanners.subprocess_runner import run_cmd
from app.core.config import cli_path, TRIVY_CACHE_DIR

logger = logging.getLogger(__name__)


def run_trivy(repo_path: str, timeout: int = 180):
    """Run trivy filesystem scan and return parsed JSON when possible.
    Uses TRIVY_CACHE_DIR to avoid repeated DB downloads. Caller may prewarm DB using scripts/prewarm_trivy.ps1
    """
    trivy_bin = cli_path('trivy')
    cache_dir = TRIVY_CACHE_DIR
    try:
        os.makedirs(cache_dir, exist_ok=True)
    except Exception:
        logger.debug("Could not ensure trivy cache dir %s", cache_dir)

    cmd = [
        trivy_bin,
        "fs",
        "--format",
        "json",
        "--cache-dir",
        cache_dir,
        repo_path,
    ]
    res = run_cmd(cmd, cwd=repo_path, timeout=timeout)
    if res.get("success"):
        try:
            parsed = json.loads(res.get("stdout") or "{}")
            return {"success": True, "output": parsed, "stdout": res.get("stdout"), "stderr": res.get("stderr")}
        except json.JSONDecodeError:
            logger.exception("Failed to parse trivy output as JSON")
            return {"success": False, "error": "json_parse_error", "stdout": res.get("stdout"), "stderr": res.get("stderr")}
    else:
        return {"success": False, "error": res.get("stderr") or res.get("error"), "stdout": res.get("stdout"), "stderr": res.get("stderr")}

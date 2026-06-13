import json
import logging
from app.services.scanners.subprocess_runner import run_cmd
from app.core.config import cli_path

logger = logging.getLogger(__name__)


def run_gitleaks(repo_path: str, timeout: int = 180):
    """Run gitleaks detect on the repository and return JSON output.
    Requires gitleaks v8+ which supports `gitleaks detect --source <path> --report-format json`.
    """
    gitleaks_bin = cli_path('gitleaks')
    cmd = [
        gitleaks_bin,
        "detect",
        "--source",
        repo_path,
        "--report-format",
        "json",
    ]
    res = run_cmd(cmd, cwd=repo_path, timeout=timeout)
    if res.get("success"):
        try:
            parsed = json.loads(res.get("stdout") or "[]")
            return {"success": True, "output": parsed, "stdout": res.get("stdout"), "stderr": res.get("stderr")}
        except json.JSONDecodeError:
            logger.exception("Failed to parse gitleaks output as JSON")
            return {"success": False, "error": "json_parse_error", "stdout": res.get("stdout"), "stderr": res.get("stderr")}
    else:
        return {"success": False, "error": res.get("stderr") or res.get("error"), "stdout": res.get("stdout"), "stderr": res.get("stderr")}

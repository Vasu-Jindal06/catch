import json
import logging
from app.services.scanners.subprocess_runner import run_cmd
from app.core.config import cli_path

logger = logging.getLogger(__name__)


def run_semgrep(repo_path: str, timeout: int = 120):
    """Run semgrep CLI against repo_path and return structured result.
    Uses cli_path to prefer venv-installed semgrep.
    Returns dict: {success: bool, output: dict (if success), stdout:, stderr:, error:}
    """
    semgrep_bin = cli_path('semgrep')
    cmd = [
        semgrep_bin,
        "--config",
        "auto",
        "--json",
        repo_path,
    ]

    res = run_cmd(cmd, cwd=repo_path, timeout=timeout)
    # Even if semgrep exits non-zero, it may still emit JSON to stdout. Try parsing stdout first.
    stdout = res.get("stdout") or ""
    stderr = res.get("stderr") or ""
    if stdout.strip():
        try:
            parsed = json.loads(stdout)
            return {"success": True, "output": parsed, "stdout": stdout, "stderr": stderr}
        except json.JSONDecodeError:
            logger.debug("Semgrep stdout not JSON; continuing to treat as error")
    # Fallback to prior behavior
    if res.get("success"):
        return {"success": True, "output": {}, "stdout": stdout, "stderr": stderr}
    else:
        return {"success": False, "error": stderr or res.get("error"), "stdout": stdout, "stderr": stderr}

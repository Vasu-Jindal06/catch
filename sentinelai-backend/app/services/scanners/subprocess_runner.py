import subprocess
import time
import logging

logger = logging.getLogger(__name__)


def run_cmd(cmd, cwd=None, timeout=300):
    """Run a command and capture stdout/stderr. Returns dict with success, stdout, stderr, returncode, elapsed, error(if any).
    Use UTF-8 decoding with replacement to avoid UnicodeDecodeError on Windows.
    """
    start = time.time()
    try:
        logger.info("Running command: %s (cwd=%s)", cmd, cwd)
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            text=True,
            encoding='utf-8',
            errors='replace',
        )
        elapsed = time.time() - start
        return {
            "success": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "elapsed": elapsed,
        }
    except subprocess.TimeoutExpired as e:
        elapsed = time.time() - start
        logger.exception("Command timeout: %s", cmd)
        return {"success": False, "error": "timeout", "stdout": getattr(e, 'stdout', ''), "stderr": getattr(e, 'stderr', ''), "elapsed": elapsed}
    except Exception as e:
        elapsed = time.time() - start
        logger.exception("Command failed: %s", cmd)
        return {"success": False, "error": str(e), "stdout": "", "stderr": "", "elapsed": elapsed}

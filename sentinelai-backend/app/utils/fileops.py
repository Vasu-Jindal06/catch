import shutil
import os
import logging
import stat

logger = logging.getLogger(__name__)

def _on_rm_error(func, path, exc_info):
    """Attempt to fix permission issues and retry removal."""
    try:
        os.chmod(path, stat.S_IWRITE)
    except Exception:
        pass
    try:
        func(path)
    except Exception:
        logger.exception("Failed during onerror retry for %s", path)


def safe_remove_dir(path: str):
    try:
        if os.path.exists(path):
            # Walk and make files writable
            for root, dirs, files in os.walk(path):
                for name in files:
                    fp = os.path.join(root, name)
                    try:
                        os.chmod(fp, stat.S_IWRITE)
                    except Exception:
                        pass
            shutil.rmtree(path, onerror=_on_rm_error)
            logger.info("Removed %s", path)
    except Exception as e:
        logger.exception("Failed removing dir %s: %s", path, e)

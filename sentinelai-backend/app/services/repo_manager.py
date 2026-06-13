import os
import uuid
import logging
from git import Repo, GitCommandError
from app.core.config import CLONE_BASE_DIR, CLONE_TIMEOUT, MAX_REPO_SIZE_MB
from app.utils.fileops import safe_remove_dir

logger = logging.getLogger(__name__)


def _ensure_base():
    os.makedirs(CLONE_BASE_DIR, exist_ok=True)


def clone_repo(repo_url: str, branch: str = None, depth: int = 1, timeout: int = None) -> str:
    """Clone a repository shallowly into CLONE_BASE_DIR and return local path.

    Raises Exception on failure. Caller should call remove_repo to cleanup when done.
    """
    timeout = timeout or CLONE_TIMEOUT
    _ensure_base()
    dest = os.path.join(CLONE_BASE_DIR, f"{uuid.uuid4()}")
    try:
        logger.info("Cloning %s into %s", repo_url, dest)
        if branch:
            Repo.clone_from(repo_url, dest, depth=depth, branch=branch)
        else:
            Repo.clone_from(repo_url, dest, depth=depth)

        size_mb = _dir_size_mb(dest)
        if size_mb > MAX_REPO_SIZE_MB:
            raise Exception(f"Repo too large: {size_mb:.1f}MB > {MAX_REPO_SIZE_MB}MB")

        return dest
    except GitCommandError as e:
        safe_remove_dir(dest)
        logger.exception("Git clone failed")
        raise Exception(f"Git clone failed: {str(e)}")
    except Exception:
        safe_remove_dir(dest)
        raise


def remove_repo(path: str):
    safe_remove_dir(path)


def _dir_size_mb(path: str) -> float:
    total = 0
    for root, dirs, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            try:
                total += os.path.getsize(fp)
            except OSError:
                pass
    return total / (1024 * 1024)

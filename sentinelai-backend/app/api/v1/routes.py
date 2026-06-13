from fastapi import APIRouter, HTTPException
from app.api.v1.schemas import RepoRequest, ScanResponse
from app.services.repo_manager import clone_repo, remove_repo
from app.services.scanners.semgrep_runner import run_semgrep
from app.services.scanners.trivy_runner import run_trivy
from app.services.scanners.gitleaks_runner import run_gitleaks
from app.services.normalizer import normalize_semgrep, normalize_trivy, normalize_gitleaks
from app.utils.url_validation import validate_repo_url
import traceback
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/scan", response_model=ScanResponse)
def scan_repo(req: RepoRequest):
    repo_path = None
    errors = []
    raw_scans = {}
    findings = []
    try:
        # Validate URL (reject private/local addresses)
        try:
            validate_repo_url(str(req.repo_url))
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))

        repo_path = clone_repo(str(req.repo_url), branch=req.branch)

        # Semgrep
        semgrep_res = run_semgrep(repo_path)
        raw_scans['semgrep'] = semgrep_res
        if semgrep_res.get('success'):
            findings.extend(normalize_semgrep(semgrep_res.get('output')))
        else:
            errors.append(f"semgrep: {semgrep_res.get('error')}")

        # Trivy
        trivy_res = run_trivy(repo_path)
        raw_scans['trivy'] = trivy_res
        if trivy_res.get('success'):
            findings.extend(normalize_trivy(trivy_res.get('output')))
        else:
            errors.append(f"trivy: {trivy_res.get('error')}")

        # Gitleaks
        gitleaks_res = run_gitleaks(repo_path)
        raw_scans['gitleaks'] = gitleaks_res
        if gitleaks_res.get('success'):
            findings.extend(normalize_gitleaks(gitleaks_res.get('output')))
        else:
            errors.append(f"gitleaks: {gitleaks_res.get('error')}")

        # Attempt to notify n8n if configured
        try:
            from app.services.notifier import send_to_n8n
            from app.core.config import N8N_WEBHOOK_URL
            payload = {
                "repo_url": str(req.repo_url),
                "repo_path": repo_path,
                "findings": findings,
                "raw_scans": raw_scans,
                "errors": errors,
            }
            if N8N_WEBHOOK_URL:
                notify_res = send_to_n8n(payload)
                raw_scans['n8n'] = notify_res
                if not notify_res.get('success'):
                    errors.append(f"n8n: {notify_res.get('error') or notify_res.get('text')}")
        except Exception as e:
            logger.exception("Notifier failed: %s", e)
            errors.append(f"notifier_exception: {str(e)}")

        return ScanResponse(success=True, repo_path=repo_path, findings=findings, raw_scans=raw_scans, errors=errors)
    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        errors.append(str(e))
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if repo_path:
            try:
                remove_repo(repo_path)
            except Exception:
                logger.exception("Failed to cleanup repo %s", repo_path)

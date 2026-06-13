import logging
import requests
from typing import Dict, Any
from app.core.config import N8N_WEBHOOK_URL

logger = logging.getLogger(__name__)


def send_to_n8n(payload: Dict[str, Any], timeout: int = 10) -> Dict[str, Any]:
    """Send payload to configured n8n webhook. Returns dict with success and response info."""
    if not N8N_WEBHOOK_URL:
        return {"success": False, "error": "no_webhook_configured"}
    try:
        resp = requests.post(N8N_WEBHOOK_URL, json=payload, timeout=timeout)
        return {"success": resp.ok, "status_code": resp.status_code, "text": resp.text}
    except Exception as e:
        logger.exception("Failed sending to n8n: %s", e)
        return {"success": False, "error": str(e)}

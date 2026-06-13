import logging
from typing import List, Dict

logger = logging.getLogger(__name__)


def normalize_semgrep(raw: Dict) -> List[Dict]:
    """Normalize semgrep JSON into common finding schema.

    Common schema fields: id, tool, file_path, start_line, end_line, severity, rule_id, message, metadata
    """
    findings = []
    if not raw or not isinstance(raw, dict):
        return findings

    results = raw.get("results") or []
    for r in results:
        try:
            rule_id = r.get("check_id") or r.get("extra", {}).get("check_id") or r.get("extra", {}).get("id")
            path = r.get("path") or (r.get("extra", {}).get("metadata", {}).get("path")) or r.get("extra", {}).get("path")
            start = r.get("start") or {}
            end = r.get("end") or {}
            start_line = start.get("line") if isinstance(start, dict) else None
            end_line = end.get("line") if isinstance(end, dict) else None
            severity = (r.get("extra", {}).get("severity") or r.get("extra", {}).get("metadata", {}).get("severity") or "UNKNOWN")
            message = r.get("extra", {}).get("message") or r.get("extra", {}).get("metadata", {}).get("message") or r.get("extra", {}).get("meta", {}).get("message") or r.get("extra", {}).get("msg") or r.get("message") or ""
            metadata = r.get("extra", {}).get("metadata") or {}

            finding = {
                "id": rule_id or f"semgrep-{hash(str(r))}",
                "tool": "semgrep",
                "file_path": path,
                "start_line": start_line,
                "end_line": end_line,
                "severity": severity,
                "rule_id": rule_id,
                "message": message,
                "metadata": metadata,
            }
            findings.append(finding)
        except Exception as e:
            logger.exception("Failed normalizing semgrep result: %s", e)
    return findings


def normalize_trivy(raw: Dict) -> List[Dict]:
    findings = []
    if not raw or not isinstance(raw, dict):
        return findings
    results = raw.get("Results") or []
    for res in results:
        target = res.get("Target")
        vulns = res.get("Vulnerabilities") or []
        for v in vulns:
            try:
                finding = {
                    "id": v.get("VulnerabilityID") or v.get("VulnID"),
                    "tool": "trivy",
                    "file_path": target,
                    "start_line": None,
                    "end_line": None,
                    "severity": v.get("Severity"),
                    "rule_id": v.get("VulnerabilityID"),
                    "message": v.get("Title") or v.get("Description"),
                    "metadata": {
                        "pkg_name": v.get("PkgName"),
                        "installed_version": v.get("InstalledVersion"),
                        "fixed_version": v.get("FixedVersion"),
                        "primary_url": v.get("PrimaryURL"),
                    },
                }
                findings.append(finding)
            except Exception as e:
                logger.exception("Failed normalizing trivy vuln: %s", e)
    return findings


def normalize_gitleaks(raw: List[Dict]) -> List[Dict]:
    findings = []
    if not raw:
        return findings
    # gitleaks JSON is often an array of findings
    for r in raw:
        try:
            file_path = r.get("file") or r.get("File") or r.get("path")
            line = r.get("line") or r.get("Line")
            rule = r.get("rule") or r.get("Rule") or r.get("description")
            message = r.get("offender") or r.get("commit") or r.get("reason") or r.get("entropy") or ""
            finding = {
                "id": r.get("rule") or r.get("id") or f"gitleaks-{hash(str(r))}",
                "tool": "gitleaks",
                "file_path": file_path,
                "start_line": int(line) if line else None,
                "end_line": int(line) if line else None,
                "severity": "HIGH",
                "rule_id": rule,
                "message": message,
                "metadata": r,
            }
            findings.append(finding)
        except Exception as e:
            logger.exception("Failed normalizing gitleaks result: %s", e)
    return findings

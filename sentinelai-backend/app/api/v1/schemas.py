from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Dict, Any

class RepoRequest(BaseModel):
    repo_url: HttpUrl
    branch: Optional[str] = None

class CommonFinding(BaseModel):
    id: Optional[str]
    tool: str
    file_path: Optional[str]
    start_line: Optional[int]
    end_line: Optional[int]
    severity: Optional[str]
    rule_id: Optional[str]
    message: Optional[str]
    metadata: Optional[Dict[str, Any]] = None

class ScanResponse(BaseModel):
    success: bool
    repo_path: Optional[str] = None
    findings: Optional[List[CommonFinding]] = []
    raw_scans: Optional[Dict[str, Any]] = {}
    errors: Optional[List[str]] = []

class CloneResponse(BaseModel):
    success: bool
    repo_path: Optional[str] = None
    message: Optional[str] = None

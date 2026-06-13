SentinelAI Backend (Milestone A)

Setup:
1. python -m venv .venv
2. .\.venv\Scripts\activate
3. pip install -r requirements.txt

Run:
1. uvicorn app.main:app --reload

Test:
POST http://localhost:8000/api/v1/scan
Body: {"repo_url":"https://github.com/octocat/Hello-World"}

Expected: {"success": true, "repo_path": "C:\\...", "message": "Cloned successfully"}

Notes:
- Git must be installed and on PATH for gitpython to work.
- Scanner CLIs are not yet integrated; this milestone only clones repos safely.

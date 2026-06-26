"""
Verifier for the log-report task.

Each test maps 1:1 to a numbered success criterion in instruction.md and checks
the real contents of /app/report.json (not merely that a file exists). Expected
values are computed from the fixed /app/access.log input:
  total_requests = 6, unique_ips = 3, top_path = "/index.html".
"""

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in the log (6)."""
    assert _load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert _load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    assert _load_report()["top_path"] == "/index.html"

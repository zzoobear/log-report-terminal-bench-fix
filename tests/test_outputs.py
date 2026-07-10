import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    """Load the report as JSON for the success-criterion checks."""
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_exists_and_has_exact_schema():
    """Criterion 1: report.json is a valid JSON object with exactly the required keys."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == EXPECTED_KEYS, "report.json has an incorrect key set"
    assert type(report["total_requests"]) is int, "total_requests must be a JSON integer"
    assert type(report["unique_ips"]) is int, "unique_ips must be a JSON integer"
    assert isinstance(report["top_path"], str), "top_path must be a JSON string"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty access-log entries."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most frequent path using first occurrence as tie-breaker."""
    assert load_report()["top_path"] == "/index.html"

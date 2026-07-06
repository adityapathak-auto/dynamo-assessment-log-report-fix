import json
import pytest
from pathlib import Path


@pytest.fixture
def report_data():
    """Loads the report data, failing if the file doesn't exist."""
    assert Path("/app/report.json").exists(), "report.json was not created"
    with open("/app/report.json") as f:
        return json.load(f)


def test_total_requests(report_data):
    """Verifies the total_requests criterion."""
    assert report_data.get("total_requests") == 6, "total_requests is incorrect"


def test_unique_ips(report_data):
    """Verifies the unique_ips criterion."""
    assert report_data.get("unique_ips") == 3, "unique_ips is incorrect"


def test_top_path(report_data):
    """Verifies the top_path criterion."""
    assert report_data.get("top_path") == "/index.html", "top_path is incorrect"

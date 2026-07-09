import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _compute_expected():
    """Independently recompute the correct answer from access.log (not by
    importing the oracle) so the verifier is not fooled by a copied file."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths


def test_report_is_valid_json():
    """Verifies instruction.md success criterion 1: /app/report.json exists
    and contains a valid JSON object."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests_correct():
    """Verifies instruction.md success criterion 2: total_requests equals
    the total number of log lines in access.log."""
    expected_total, _, _ = _compute_expected()
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {data.get('total_requests')}"
    )


def test_unique_ips_correct():
    """Verifies instruction.md success criterion 3: unique_ips equals the
    number of distinct client IP addresses in access.log."""
    _, expected_unique_ips, _ = _compute_expected()
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == expected_unique_ips, (
        f"expected unique_ips={expected_unique_ips}, got {data.get('unique_ips')}"
    )


def test_top_path_correct():
    """Verifies instruction.md success criterion 4: top_path equals the
    request path with the highest count (ties allowed)."""
    _, _, paths = _compute_expected()
    top_count = max(paths.values())
    acceptable_top_paths = {p for p, c in paths.items() if c == top_count}
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") in acceptable_top_paths, (
        f"expected top_path in {acceptable_top_paths}, got {data.get('top_path')}"
    )
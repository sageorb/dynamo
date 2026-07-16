import json
import re
from collections import Counter
from pathlib import Path

import pytest

OUTPUT_REPORT = Path("/app/report.json")
INPUT_PATH = Path("/app/access.log")

# keys needed for the results file to be valid
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


# collect data from results file for valudation
@pytest.fixture(scope="module")
def report_object() -> dict:
    """Parses /app/report.json once so value-checking tests don't re-read it."""
    assert OUTPUT_REPORT.exists(), "no report.json found"
    return json.loads(OUTPUT_REPORT.read_text())


# compute expected values from reviewing input data file
@pytest.fixture(scope="module")
def expected() -> dict:
    paths, ips, total = Counter(), set(), 0
    with open(INPUT_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }

# Confirming the generated report contains valid json data
def test_report_is_json_file():
    assert OUTPUT_REPORT.exists(), "report not found"
    try:
        json.loads(OUTPUT_REPORT.read_text())
    except json.JSONDecodeError as e:
        pytest.fail(f"Invlaid JSON in report: {e}")

# Confirming required keys are present
def test_report_has_exact_keys(report_object):
    assert set(report_object.keys()) == REQUIRED_KEYS, (f"required keys missing in JSON")

# Confirming total count is correct
def test_total_requests_correct(report_object, expected):
    assert report_object.get("total_requests") == expected["total_requests"], (f"Incorrect total count")

# Confirming unique address count
def test_unique_ips_correct(report_object, expected):
    assert report_object.get("unique_ips") == expected["unique_ips"], (f"Incorrect unique count")

# Confirming top path string
def test_top_path_correct(report_object, expected):
    assert report_object.get("top_path") == expected["top_path"], (f"Incorrect top path")

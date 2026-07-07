import json
import os
import pytest

EXPECTED_TOTAL_REQUESTS = 1000
EXPECTED_UNIQUE_IPS = 45
EXPECTED_STATUS_CODES = {"200": 850, "404": 100, "500": 50}

@pytest.fixture(scope="module")
def report_data():
    assert os.path.exists("report.json"), "report.json was not created."
    with open("report.json", "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            pytest.fail("report.json is not a valid JSON file.")

def test_criterion_1(report_data):
    assert isinstance(report_data, dict), "The JSON root must be an object (dictionary)."

def test_criterion_2(report_data):
    assert "total_requests" in report_data, "Missing 'total_requests' key."
    assert report_data["total_requests"] == EXPECTED_TOTAL_REQUESTS, \
        f"Expected {EXPECTED_TOTAL_REQUESTS} total requests, got {report_data['total_requests']}."

def test_criterion_3(report_data):
    assert "unique_ips" in report_data, "Missing 'unique_ips' key."
    assert report_data["unique_ips"] == EXPECTED_UNIQUE_IPS, \
        f"Expected {EXPECTED_UNIQUE_IPS} unique IPs, got {report_data['unique_ips']}."

def test_criterion_4(report_data):
    assert "status_codes" in report_data, "Missing 'status_codes' key."
    actual_status_codes = {str(k): v for k, v in report_data["status_codes"].items()}
    assert actual_status_codes == EXPECTED_STATUS_CODES, \
        f"Status code aggregation mismatch. Expected {EXPECTED_STATUS_CODES}, got {actual_status_codes}."

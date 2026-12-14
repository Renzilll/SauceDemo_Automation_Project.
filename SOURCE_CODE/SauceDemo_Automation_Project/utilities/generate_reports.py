"""Builds the documentation tables from the REAL suite and the REAL last run.

Run after `pytest`:   python utilities/generate_reports.py

Outputs (in reports/):
  test_cases.csv         - test case documentation (ID, module, scenario, pre, data, steps, expected,
                           actual result, status) - Actual/Status come from reports/junit.xml
  execution_summary.md   - Total / Passed / Failed / Skipped(+xfail) / Pass rate = passed/(passed+failed)
"""
import csv
import os
import re
import sys
import xml.etree.ElementTree as ET

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT)


class Collector:
    def __init__(self):
        self.rows = []

    def pytest_collection_modifyitems(self, items):
        for item in items:
            self.rows.append((item.name, item.module.__name__, item.function.__doc__ or "",
                              item.callspec.id if hasattr(item, "callspec") else ""))


DEFAULT_PRE = {
    "test_login": "User is on the login page",
    "test_inventory": "Logged in as standard_user; inventory page displayed",
    "test_cart": "Logged in as standard_user; Backpack and Bike Light added; cart page open",
    "test_checkout": "Logged in; items in cart; checkout information page open",
    "test_overview": "Logged in; items in cart; valid customer info submitted; overview page open",
    "test_order": "Order placed; confirmation page displayed",
    "test_logout": "Logged in as standard_user (or not logged in for direct-URL tests)",
    "test_special_users": "User is on the login page; special account credentials",
}


def parse_doc(doc):
    lines = [l.strip() for l in doc.strip().splitlines() if l.strip()]
    fields = {"scenario": lines[0] if lines else ""}
    for line in lines[1:]:
        for key in ("Pre", "Data", "Steps", "Expected"):
            if line.startswith(key + ":"):
                fields[key] = line.split(":", 1)[1].strip()
    return fields


def read_status():
    path = os.path.join(ROOT, "reports", "junit.xml")
    status = {}
    if not os.path.exists(path):
        return status
    for case in ET.parse(path).getroot().iter("testcase"):
        name = case.get("name")
        if case.find("failure") is not None or case.find("error") is not None:
            node = case.find("failure") if case.find("failure") is not None else case.find("error")
            status[name] = ("FAIL", (node.get("message") or "")[:200].replace("\n", " "))
        elif case.find("skipped") is not None:
            node = case.find("skipped")
            kind = "XFAIL" if node.get("type") == "pytest.xfail" else "SKIPPED"
            status[name] = (kind, (node.get("message") or "")[:200])
        else:
            status[name] = ("PASS", "As expected")
    return status


def main():
    collector = Collector()
    pytest.main(["--collect-only", "-q", "-o", "addopts=", "-p", "no:cacheprovider", "tests"],
                plugins=[collector])
    status = read_status()

    out = os.path.join(ROOT, "reports")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "test_cases.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["Test Case ID", "Module", "Test Scenario", "Preconditions", "Test Data", "Test Steps",
                    "Expected Result", "Actual Result", "Status", "Remarks"])
        for name, module, doc, param_id in collector.rows:
            f = parse_doc(doc)
            m = re.search(r"TC-[A-Z]+-\d+", param_id + " " + f["scenario"])
            tc_id = m.group(0) if m else name
            scenario = re.sub(r"^TC-[A-Z]+-\d+:\s*", "", f["scenario"])
            if param_id:
                scenario += f" [{re.sub(r'^TC-[A-Z]+-\d+-', '', param_id)}]"
            st, actual = status.get(name, ("NOT RUN", "Run pytest first"))
            key = module.split(".")[-1]
            pre = f.get("Pre") or DEFAULT_PRE.get(key, "")
            steps = f.get("Steps") or f"Run automated script {key}.py::{name}"
            w.writerow([tc_id, module.replace("tests.", "").replace("test_", "").title(), scenario,
                        pre, f.get("Data", param_id), steps, f.get("Expected", ""),
                        actual, st, "See screenshots/ if FAIL/XFAIL"])

    counts = {"PASS": 0, "FAIL": 0, "SKIPPED": 0, "XFAIL": 0}
    for st, _ in status.values():
        counts[st] = counts.get(st, 0) + 1
    executed = counts["PASS"] + counts["FAIL"]
    rate = (counts["PASS"] / executed * 100) if executed else 0.0
    with open(os.path.join(out, "execution_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("# Test Execution Summary (from reports/junit.xml)\n\n| Result | Number |\n|---|---|\n")
        fh.write(f"| Total Test Cases | {len(status)} |\n| Passed | {counts['PASS']} |\n")
        fh.write(f"| Failed | {counts['FAIL']} |\n| Skipped | {counts['SKIPPED']} |\n")
        fh.write(f"| XFAIL (observed anomalies, excluded from pass rate) | {counts['XFAIL']} |\n")
        fh.write(f"| Pass Rate | {rate:.2f}% |\n\nPass Rate = Passed / (Passed + Failed) x 100\n")
    print(f"Wrote reports/test_cases.csv and reports/execution_summary.md  (pass rate {rate:.2f}%)")


if __name__ == "__main__":
    main()

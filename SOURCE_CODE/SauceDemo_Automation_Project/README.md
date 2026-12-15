# SauceDemo Automation Project
Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver:
A Case Study of the SauceDemo E-Commerce Application — IT-TESTQUA31 Final Project

Target: https://www.saucedemo.com/ · Browser: Chrome (Firefox optional) · 80+ automated tests, Page Object Model.

## 1. Setup
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```
Requirements: Python 3.9+, Google Chrome (Selenium 4.6+ downloads the driver automatically).

## 2. Run
```bash
pytest                                   # all tests -> reports/test_report.html + reports/junit.xml
pytest tests/test_login.py               # one module
pytest -m smoke                          # only smoke tests   (also: negative, positive, boundary, ui, data_validation, regression, observation)
pytest --headless                        # no browser window
pytest --human                           # (already on in pytest.ini) types like a person + 3 s pause per action; remove "--human" from pytest.ini for fast full runs
pytest tests/test_login.py --slow 2      # demo mode: 2-second pause after each click/typing (for presentations)
pytest --browser firefox                 # cross-browser run
pytest -n 4                              # parallel (pytest-xdist)
pytest --reruns 1                        # rerun flaky failures (pytest-rerunfailures)
python utilities/generate_reports.py     # builds reports/test_cases.csv + reports/execution_summary.md
```
Failure screenshots are saved in `screenshots/` (unique name per test + worker + timestamp) and embedded in the HTML report.

## 3. Structure
```
config/config.py        base URL, credentials, expected messages, product catalogue
pages/                  Page Object classes (BasePage + Login, Inventory, Cart, Checkout, Overview, Complete)
tests/                  test_login, test_inventory, test_cart, test_checkout, test_overview, test_order, test_logout, test_special_users
utilities/helpers.py    money parsing, tax/total calculation, filenames
utilities/generate_reports.py   test-case table + execution summary from real results
conftest.py             driver fixture, page fixtures, --browser/--headless, screenshot hook
pytest.ini              markers, default options (HTML + JUnit report)
```

## 4. Notes
* `pytest.ini` has `--slow 3` (3-second demo pause after each click/typing, so VS Code Testing-panel runs are easy to watch). For fast runs remove `--human` and set `--slow 0` in `pytest.ini` (`--slow 0` alone keeps the 3 s pause while `--human` is on).
* Only explicit waits (`WebDriverWait`) are used — no `time.sleep()` and no implicit wait.
* `test_special_users.py` tests are `xfail(strict=False)` observations: XFAIL = the quirky account misbehaved (record it as an observation, not automatically as a defect); XPASS = it behaved normally.
* A failing test is not automatically an application bug — check the screenshot first to decide between an app defect and a script/locator problem.

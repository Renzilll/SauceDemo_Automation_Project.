# Test Execution Report

| Field | Value |
|---|---|
| Project | SauceDemo Automation – IT-TESTQUA31 Final Project |
| Tester | REYES, _(first name)_ — _(YR)_ _(SECTION)_ |
| Execution date | December 14, 2026 (run started 10:26 PM, finished 11:11 PM, Asia/Taipei) |
| Environment | Windows, Chrome _(version – see chrome://version)_, Python _(version – run `python --version`)_ |
| Command used | `pytest` (config in pytest.ini: `--human -v -ra --slow 3 --html=reports/test_report.html --self-contained-html --junitxml=reports/junit.xml`) |
| Total execution time | 2732.8 s (45 min 34 s). Long because `--slow 3` adds a 3-second demo pause after every action; it is not a performance problem of the app. |
| Report files | `reports/test_report.html`, `reports/junit.xml` (copies in `TEST_REPORTS/`) |

## Results
| Result | Number |
|---|---|
| Total test cases | 84 |
| Passed | 77 |
| Failed | 0 |
| Skipped | 0 |
| XFAIL (special-account observations) | 7 |
| Pass rate = Passed / (Passed + Failed) x 100 | 77 / (77 + 0) x 100 = **100.00%** |

XFAIL tests are excluded from the pass rate (they are expected failures that document actual behaviour of the application).

## Results per module
| Module | Total | Passed | Failed | XFAIL/Skipped |
|---|---|---|---|---|
| Login | 19 | 19 | 0 | 0 |
| Inventory | 16 | 16 | 0 | 0 |
| Cart | 11 | 10 | 0 | 1 |
| Checkout Information | 9 | 9 | 0 | 0 |
| Checkout Overview | 10 | 10 | 0 | 0 |
| Order Completion | 5 | 5 | 0 | 0 |
| Logout / Access control | 7 | 7 | 0 | 0 |
| Special accounts | 7 | 1 | 0 | 6 |
| **Total** | **84** | **77** | **0** | **7** |

## Failed / XFAIL tests (one row each, based on the screenshot)
No test FAILED. The 7 XFAIL results are the tests whose "expected (normal) behaviour" assertion did not hold:

| Test ID | Classification | Screenshot file | Notes |
|---|---|---|---|
| TC-CART-011 `test_checkout_blocked_with_empty_cart` | **Application defect (design weakness)** → BUG-001 | `tests_test_cart.py_test_checkout_blocked_with_empty_cart__main__20261214_223149_057296.png` | With an empty cart, clicking Checkout still opened the checkout information page. |
| TC-SPEC-001 `test_problem_user_unique_product_images` | Account observation → OBS-001 | `tests_test_special_users.py_test_problem_user_unique_product_images__main__20261214_230800_655548.png` | Expected six different images; assertion did not hold. |
| TC-SPEC-002 `test_problem_user_sort_z_to_a` | Account observation → OBS-002 | `tests_test_special_users.py_test_problem_user_sort_z_to_a__main__20261214_230821_274446.png` | Z-to-A order not produced. |
| TC-SPEC-003 `test_problem_user_add_all_products` | Account observation → OBS-003 | `tests_test_special_users.py_test_problem_user_add_all_products__main__20261214_230900_937507.png` | Cart badge did not reach 6. |
| TC-SPEC-004 `test_problem_user_last_name_field` | Account observation → OBS-004 | `tests_test_special_users.py_test_problem_user_last_name_field__main__20261214_230943_253890.png` | Last-name field did not keep "Dela Cruz". |
| TC-SPEC-005 `test_error_user_full_purchase` | Account observation → OBS-005 | `tests_test_special_users.py_test_error_user_full_purchase__main__20261214_231045_628160.png` | Purchase could not be completed normally. |
| TC-SPEC-007 `test_visual_user_prices` | Account observation → OBS-006 | `tests_test_special_users.py_test_visual_user_prices__main__20261214_231132_660625.png` | Prices differed from the standard catalogue. |

Also recorded (PASS): TC-SPEC-006 `test_performance_glitch_user_login_time` — login reached the inventory page. In junit.xml it took 27.4 s versus about 19.7 s for the same login as standard_user (both include the 3 s demo pauses), i.e. roughly 7 s slower. The exact value printed by the test is in the console / HTML report output.

Note: tests are marked `xfail(strict=False)`, so any exception would also show as XFAIL. Each row above was therefore classified from its screenshot, not from the XFAIL status alone.

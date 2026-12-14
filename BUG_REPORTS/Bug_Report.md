# Defect / Bug Report
Source: actual run of December 14, 2026 (84 tests: 77 passed, 0 failed, 7 XFAIL).
Each item was checked against its failure screenshot to separate **application defects** from **automation/script failures** and **intended anomalies of special accounts**. Script failures found in the final run: none.

## Application defect

| Field | BUG-001 |
|---|---|
| Module | Shopping Cart / Checkout |
| Bug Title | Checkout can be started with an empty cart |
| Severity | Low–Medium (design weakness; no data loss) |
| Priority | Medium |
| Steps to Reproduce | 1. Open https://www.saucedemo.com/ and log in as `standard_user` / `secret_sauce`. 2. Do not add any product. 3. Click the cart icon. 4. Click **Checkout**. |
| Expected Result | Checkout is blocked (button disabled or a message is shown) because there are no items to buy. |
| Actual Result | The "Checkout: Your Information" page opens, so an order for zero items can be continued. |
| Evidence | `SCREENSHOTS/tests_test_cart.py_test_checkout_blocked_with_empty_cart__main__20261214_223149_057296.png`; test `tests/test_cart.py::test_checkout_blocked_with_empty_cart` (TC-CART-011), XFAIL in `reports/junit.xml` |
| Status | Open |

## Observations of special accounts (not classified as defects, per the project guidelines)

| ID | Account / Test | Expected (normal) behaviour | Observed | Evidence |
|---|---|---|---|---|
| OBS-001 | problem_user – TC-SPEC-001 | Each product shows its own image | Expectation not met (known problem_user behaviour) | `tests_test_special_users.py_test_problem_user_unique_product_images__main__20261214_230800_655548.png` |
| OBS-002 | problem_user – TC-SPEC-002 | Sort Z to A orders names in reverse alphabetical order | Expectation not met | `..._test_problem_user_sort_z_to_a__main__20261214_230821_274446.png` |
| OBS-003 | problem_user – TC-SPEC-003 | Adding all six products gives badge = 6 | Expectation not met | `..._test_problem_user_add_all_products__main__20261214_230900_937507.png` |
| OBS-004 | problem_user – TC-SPEC-004 | Last name field keeps "Dela Cruz" | Expectation not met | `..._test_problem_user_last_name_field__main__20261214_230943_253890.png` |
| OBS-005 | error_user – TC-SPEC-005 | Purchase completes with "Thank you for your order!" | Expectation not met | `..._test_error_user_full_purchase__main__20261214_231045_628160.png` |
| OBS-006 | visual_user – TC-SPEC-007 | Prices equal the standard catalogue prices | Expectation not met | `..._test_visual_user_prices__main__20261214_231132_660625.png` |
| OBS-007 | performance_glitch_user – TC-SPEC-006 | Login succeeds (speed is observed, not pass/fail) | Passed; login took about 7 s longer than standard_user (27.4 s vs 19.7 s in junit.xml, both incl. demo pauses) | `reports/junit.xml` |

_Replace "Expectation not met" with one specific sentence per row after opening its screenshot (for example, "all six products show the same image")._

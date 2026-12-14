# Test Summary Report

**Project:** Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application
**Tester:** REYES, _(first name)_ — _(YR)_ _(SECTION)_ **Date:** December 14, 2026

| Result | Number |
|---|---|
| Total Test Cases | 84 |
| Passed | 77 |
| Failed | 0 |
| Skipped / XFAIL | 0 skipped / 7 XFAIL |
| Pass Rate = Passed / (Passed + Failed) × 100 | 77 / (77 + 0) × 100 = **100.00%** |

## Overall result
All six application modules (Login, Product Inventory, Shopping Cart, Checkout Information, Checkout Overview, Order Completion and Logout) were exercised with positive, negative, boundary-value, UI, data-validation, regression and access-control tests. Every test that targets standard application behaviour passed, including the price, tax and total calculations and the access-control checks after logout. No automation script failure occurred in the final run.

## Failed tests explained
No test failed. Seven tests ended as XFAIL (expected failure) and were classified as follows:

| Test | Classification | Explanation |
|---|---|---|
| TC-CART-011 – checkout with empty cart | **Application defect (design weakness)** | The application lets a user reach checkout with zero items. See BUG-001. |
| TC-SPEC-001 – problem_user product images | Expected anomaly of a special account | Observation OBS-001. |
| TC-SPEC-002 – problem_user sort Z to A | Expected anomaly of a special account | Observation OBS-002. |
| TC-SPEC-003 – problem_user add all products | Expected anomaly of a special account | Observation OBS-003. |
| TC-SPEC-004 – problem_user last name field | Expected anomaly of a special account | Observation OBS-004. |
| TC-SPEC-005 – error_user full purchase | Expected anomaly of a special account | Observation OBS-005. |
| TC-SPEC-007 – visual_user prices | Expected anomaly of a special account | Observation OBS-006. |

TC-SPEC-006 (performance_glitch_user) passed: login succeeded, but took roughly 7 s longer than standard_user in this run.

## Recommendations
1. **Block checkout when the cart is empty** (disable the Checkout button or show a message). This is the only confirmed application defect.
2. Keep the special accounts (problem_user, error_user, visual_user, performance_glitch_user) in a separate observation suite so their known anomalies are not counted as regressions of the normal flow.
3. Add input-length validation on the checkout form (very long values are currently accepted).
4. Run the suite with `--slow 0` (or in parallel with pytest-xdist) in CI; the 45-minute run was caused by the demo pause, not by the application.
5. Extend the suite to Firefox for cross-browser coverage and re-run the whole suite after every application change (regression).

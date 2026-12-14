# Test Scenarios per Module
| Module | Scenarios | Automated tests |
|---|---|---|
| Login | valid login; invalid user/password; empty fields; locked-out; boundary inputs (whitespace, 256 chars, SQL-like, case); all public accounts; error dismiss; UI elements | `tests/test_login.py` |
| Inventory | load; count; names; prices; add one/many; remove; 4 sort orders; descriptions; images; button toggle; refresh; product detail + back | `tests/test_inventory.py` |
| Cart | open; selected items; prices; quantities; remove one/all; continue shopping; checkout; refresh; empty-cart checkout | `tests/test_cart.py` |
| Checkout Information | valid; each required field empty; all empty; numeric postal; long & special characters; cancel | `tests/test_checkout.py` |
| Checkout Overview | item list; subtotal; tax; total; cancel; finish; labels; totals for 1/3/6 items | `tests/test_overview.py` |
| Order & Logout | confirmation; message; back home; cart cleared; image; logout; access after logout; protected URLs; reset app state | `tests/test_order.py`, `tests/test_logout.py` |
| Special accounts | problem_user, error_user, performance_glitch_user, visual_user observations | `tests/test_special_users.py` |

The complete, per-case table (ID, steps, expected, actual, status) is generated into `reports/test_cases.csv` by `utilities/generate_reports.py` (copy it to TEST_CASES/).

# Technical Documentation

## Architecture (Page Object Model)
```
tests/*  ──uses──▶  fixtures (conftest.py)  ──create──▶  pages/*  ──extend──▶  BasePage  ──wraps──▶  Selenium WebDriver
                          │                                   └── config/config.py (URLs, data, messages)
                          └── screenshot hook ─▶ screenshots/ + HTML report
```
* **BasePage** – explicit-wait wrappers (`find_visible`, `find_all`, `click` with retry on stale/intercepted elements, `is_visible` catching `TimeoutException`), `back()`, `refresh()`.
* **Page classes** hold locators + actions only; **tests** hold assertions only.
* **Locator strategies used:** ID (`user-name`, `#checkout`), NAME (`password`), CSS (`[data-test='error']`, `.inventory_item_name`), XPath (product-specific Add/Remove buttons, login logo).
* **Fixtures:** `driver` (setup/teardown, `--browser`, `--headless`), `login_page`, `login_as` (factory), `inventory_page`, `cart_page`, `checkout_page`, `overview_page`, `complete_page` – each builds on the previous one so every test starts in the right state.
* **Parametrization:** negative logins, boundary logins, accounts, sorting, required checkout fields, baskets, protected URLs – every parameter has an explicit expected outcome and an ID containing its TC number.
* **Why no implicit wait / time.sleep:** mixing waits makes timing unpredictable; every wait is an explicit `WebDriverWait` condition.
* **Screenshot hook:** `pytest_runtest_makereport` saves `screenshots/<nodeid>__<worker>__<timestamp>.png` and embeds it in the HTML report; unique names make it safe with pytest-xdist.
* **Data validation:** `utilities/helpers.expected_totals` calculates subtotal/tax/total independently (Decimal, 8%) and compares with the page.
* **Special accounts:** `xfail(strict=False)` observation tests – result is recorded, not automatically called a bug.
* **Reports:** `pytest.ini` always writes `reports/test_report.html` and `reports/junit.xml`; `generate_reports.py` converts them into the test-case table and pass-rate summary.

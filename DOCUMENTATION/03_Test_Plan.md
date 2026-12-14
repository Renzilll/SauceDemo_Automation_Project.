# Test Plan

**Scope:** six modules – Login, Inventory, Cart, Checkout Information, Checkout Overview, Order Completion & Logout (+ special-account observations).
**Out of scope:** load/security penetration testing, mobile browsers.
**Objectives:** verify FR-01…FR-10 and NFR-01…NFR-05; 50+ automated cases.
**Approach:** Functional, UI, positive, negative, boundary, data-validation and regression testing, automated with Pytest + Selenium (POM). Test levels: system/UI. Markers: smoke, positive, negative, boundary, ui, data_validation, regression, observation.
**Resources:** Python 3.x, Selenium, Pytest, pytest-html, Chrome (Firefox optional), VS Code, Git/GitHub.
**Test data:** public SauceDemo accounts, password `secret_sauce`; customer Juan / Dela Cruz / 6000.
**Entry criteria:** site reachable; Chrome installed; dependencies installed.
**Exit criteria:** all planned tests executed; failures investigated and classified; reports generated.
**Environment:** Windows/Mac/Linux, Chrome (latest), internet connection.
**Defect handling:** classify each failure as *application defect*, *script/locator issue*, or *expected anomaly of a special account*.
**Schedule (edit dates):**
| Activity | Date |
|---|---|
| Analysis & test design | |
| Framework + scripts | |
| Execution & defect analysis | |
| Documentation & presentation | |

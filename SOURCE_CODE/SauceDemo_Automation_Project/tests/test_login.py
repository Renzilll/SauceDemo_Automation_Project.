"""Module 1 - Login and Authentication."""
import pytest

from config import config
from pages.inventory_page import InventoryPage

PW = config.PASSWORD


@pytest.mark.smoke
@pytest.mark.positive
def test_login_valid_credentials(login_page, driver):
    """TC-LOGIN-001: Login using valid credentials
    Pre: User is on the login page
    Data: standard_user / secret_sauce
    Steps: Enter username; enter password; click Login
    Expected: Redirected to the inventory page
    """
    login_page.login(config.USERNAME, PW)
    inventory = InventoryPage(driver).wait_until_loaded()
    assert "inventory.html" in driver.current_url
    assert inventory.get_title() == "Products"


NEGATIVE_LOGINS = [
    pytest.param("invalid_user", PW, config.ERR_INVALID_LOGIN, id="TC-LOGIN-002-invalid-username"),
    pytest.param(config.USERNAME, "wrong_password", config.ERR_INVALID_LOGIN, id="TC-LOGIN-003-invalid-password"),
    pytest.param("", PW, config.ERR_USERNAME_REQUIRED, id="TC-LOGIN-004-empty-username"),
    pytest.param(config.USERNAME, "", config.ERR_PASSWORD_REQUIRED, id="TC-LOGIN-005-empty-password"),
    pytest.param(config.LOCKED_USER, PW, config.ERR_LOCKED_OUT, id="TC-LOGIN-006-locked-out-user"),
    pytest.param("", "", config.ERR_USERNAME_REQUIRED, id="TC-LOGIN-007-both-empty"),
]


@pytest.mark.negative
@pytest.mark.parametrize("username,password,expected_error", NEGATIVE_LOGINS)
def test_login_negative(login_page, driver, username, password, expected_error):
    """Login is rejected and the exact error message is shown
    Pre: User is on the login page
    Steps: Enter the given credentials; click Login
    Expected: User stays on the login page and the expected error message is displayed
    """
    login_page.login(username, password)
    assert login_page.get_error_message() == expected_error
    assert "inventory.html" not in driver.current_url


BOUNDARY_LOGINS = [
    pytest.param(config.USERNAME + " ", PW, id="TC-LOGIN-008-trailing-space-username"),
    pytest.param("A" * 256, PW, id="TC-LOGIN-009-256-char-username"),
    pytest.param("' OR '1'='1", PW, id="TC-LOGIN-010-sql-like-username"),
    pytest.param("STANDARD_USER", PW, id="TC-LOGIN-011-uppercase-username"),
    pytest.param(config.USERNAME, "SECRET_SAUCE", id="TC-LOGIN-012-uppercase-password"),
]


@pytest.mark.boundary
@pytest.mark.negative
@pytest.mark.parametrize("username,password", BOUNDARY_LOGINS)
def test_login_boundary_values(login_page, driver, username, password):
    """Unusual input values are rejected (credentials are exact and case-sensitive)
    Pre: User is on the login page
    Steps: Enter the unusual credentials; click Login
    Expected: Invalid-credentials error is displayed, no access to inventory
    """
    login_page.login(username, password)
    assert login_page.get_error_message() == config.ERR_INVALID_LOGIN
    assert "inventory.html" not in driver.current_url


ALL_ACCOUNTS = [
    pytest.param(u, id=f"TC-LOGIN-{13 + i:03d}-{u}")
    for i, u in enumerate(["standard_user"] + config.SPECIAL_USERS)
]


@pytest.mark.positive
@pytest.mark.parametrize("username", ALL_ACCOUNTS)
def test_login_each_public_account(login_as, driver, username):
    """Every public (non locked-out) account can log in
    Pre: User is on the login page
    Steps: Log in with the account and the shared password
    Expected: Inventory page is displayed (account-specific anomalies are tested separately)
    """
    inventory = login_as(username, PW).wait_until_loaded()
    assert inventory.get_title() == "Products"


@pytest.mark.negative
@pytest.mark.ui
def test_login_error_can_be_dismissed(login_page):
    """TC-LOGIN-018: Error message can be closed with the X button
    Pre: An error message is displayed after a failed login
    Steps: Click the error close button
    Expected: Error message disappears
    """
    login_page.login("", "")
    assert login_page.get_error_message() != ""
    login_page.close_error()
    assert login_page.is_error_hidden()


@pytest.mark.ui
def test_login_page_elements(login_page):
    """TC-LOGIN-019: Login page UI elements are displayed
    Pre: User is on the login page
    Steps: Inspect the page
    Expected: Logo, username field, password field and a button labelled 'Login' are visible
    """
    assert login_page.is_visible(login_page.LOGO)
    assert login_page.username_placeholder() == "Username"
    assert login_page.is_visible(login_page.PASSWORD)
    assert login_page.login_button_label() == "Login"

"""Module 6b - Logout and Access Control."""
import pytest

from config import config
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_logout(inventory_page, driver):
    """TC-ORD-004: Logout from application
    Steps: Open the menu; click Logout
    Expected: Returns to the login page
    """
    inventory_page.logout()
    login = LoginPage(driver)
    assert login.is_displayed()
    assert driver.current_url == config.BASE_URL


@pytest.mark.negative
def test_inventory_after_logout(inventory_page, driver):
    """TC-ORD-005: Access inventory after logout
    Steps: Log out; open /inventory.html directly
    Expected: User is denied access and sees the 'only access when logged in' error
    """
    inventory_page.logout()
    driver.get(config.BASE_URL + config.INVENTORY_PATH)
    login = LoginPage(driver)
    assert login.get_error_message() == config.err_not_logged_in(config.INVENTORY_PATH)


PROTECTED = [
    pytest.param(config.CART_PATH, id="TC-ORD-008-cart"),
    pytest.param(config.CHECKOUT_ONE_PATH, id="TC-ORD-009-checkout-step-one"),
    pytest.param(config.CHECKOUT_TWO_PATH, id="TC-ORD-010-checkout-step-two"),
    pytest.param(config.CHECKOUT_COMPLETE_PATH, id="TC-ORD-011-checkout-complete"),
]


@pytest.mark.negative
@pytest.mark.parametrize("path", PROTECTED)
def test_protected_pages_without_login(driver, path):
    """Direct URL access without being logged in
    Steps: Open the protected page URL in a fresh browser
    Expected: Access denied with the login-required error message
    """
    driver.get(config.BASE_URL + path)
    assert LoginPage(driver).get_error_message() == config.err_not_logged_in(path)


@pytest.mark.regression
def test_reset_app_state_clears_cart(inventory_page):
    """TC-ORD-012: Reset App State clears the cart
    Steps: Add a product; menu -> Reset App State
    Expected: Cart badge disappears
    """
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.reset_app_state()
    inventory_page.wait.until(lambda d: inventory_page.get_cart_count() == 0)
    assert inventory_page.get_cart_count() == 0

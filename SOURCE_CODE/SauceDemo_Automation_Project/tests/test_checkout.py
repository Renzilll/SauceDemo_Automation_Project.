"""Module 4 - Checkout Information (step one)."""
import pytest

from config import config
from pages.cart_page import CartPage
from pages.overview_page import OverviewPage

C = config.CUSTOMER


@pytest.mark.smoke
@pytest.mark.positive
def test_checkout_valid_information(checkout_page, driver):
    """TC-CHK-001: Submit valid customer information
    Data: Juan / Dela Cruz / 6000
    Expected: Proceeds to the checkout overview page
    """
    checkout_page.submit(C["first"], C["last"], C["postal"])
    assert OverviewPage(driver).wait_until_loaded().get_title() == "Checkout: Overview"


REQUIRED_FIELDS = [
    pytest.param("", C["last"], C["postal"], config.ERR_FIRST_NAME, id="TC-CHK-002-empty-first-name"),
    pytest.param(C["first"], "", C["postal"], config.ERR_LAST_NAME, id="TC-CHK-003-empty-last-name"),
    pytest.param(C["first"], C["last"], "", config.ERR_POSTAL, id="TC-CHK-004-empty-postal-code"),
    pytest.param("", "", "", config.ERR_FIRST_NAME, id="TC-CHK-005-all-fields-empty"),
]


@pytest.mark.negative
@pytest.mark.parametrize("first,last,postal,expected_error", REQUIRED_FIELDS)
def test_checkout_required_fields(checkout_page, first, last, postal, expected_error):
    """Required-field validation on checkout information
    Steps: Submit the form with the given values
    Expected: Matching validation error is shown and the user stays on step one
    """
    checkout_page.submit(first, last, postal)
    assert checkout_page.get_error_message() == expected_error
    assert "checkout-step-one.html" in checkout_page.current_url


@pytest.mark.positive
def test_checkout_numeric_postal_code(checkout_page, driver):
    """TC-CHK-006: Enter numeric postal code
    Data: 12345
    Expected: Accepted, overview page opens
    """
    checkout_page.submit(C["first"], C["last"], "12345")
    assert OverviewPage(driver).wait_until_loaded().get_title() == "Checkout: Overview"


BOUNDARY_INFO = [
    pytest.param("A" * 100, "B" * 100, "9" * 20, id="TC-CHK-007-very-long-values"),
    pytest.param("Ma. Cristina-José", "O'Brien", "AB1-2CD", id="TC-CHK-008-special-characters"),
]


@pytest.mark.boundary
@pytest.mark.parametrize("first,last,postal", BOUNDARY_INFO)
def test_checkout_boundary_values(checkout_page, driver, first, last, postal):
    """Unusual but plausible customer data
    Steps: Submit long / special-character values
    Expected: Form is accepted (no validation rule forbids them) and overview opens
    """
    checkout_page.submit(first, last, postal)
    assert OverviewPage(driver).wait_until_loaded().get_title() == "Checkout: Overview"


def test_checkout_cancel_returns_to_cart(checkout_page, driver):
    """TC-CHK-009: Cancel on checkout information
    Expected: Returns to the cart page with items intact
    """
    checkout_page.cancel()
    cart = CartPage(driver).wait_until_loaded()
    assert cart.get_item_names() == config.SELECTED_ITEMS

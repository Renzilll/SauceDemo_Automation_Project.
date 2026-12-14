"""Module 5 - Checkout Overview (step two)."""
import pytest

from config import config
from pages.inventory_page import InventoryPage
from utilities.helpers import expected_totals

SELECTED_PRICES = [config.PRICE_BY_NAME[n] for n in config.SELECTED_ITEMS]


def test_overview_item_list(overview_page):
    """TC-OVR-001: Verify checkout item list
    Expected: The selected items are listed
    """
    assert overview_page.get_title() == "Checkout: Overview"
    assert overview_page.get_item_names() == config.SELECTED_ITEMS


@pytest.mark.data_validation
def test_overview_item_total(overview_page):
    """TC-OVR-002: Verify item total
    Expected: Subtotal equals the sum of item prices (29.99 + 9.99 = 39.98)
    """
    assert overview_page.get_subtotal() == expected_totals(SELECTED_PRICES)[0]


@pytest.mark.data_validation
def test_overview_tax(overview_page):
    """TC-OVR-003: Verify tax calculation
    Expected: Tax is 8% of the subtotal, rounded to 2 decimals (3.20)
    """
    assert overview_page.get_tax() == expected_totals(SELECTED_PRICES)[1]


@pytest.mark.data_validation
def test_overview_final_total(overview_page):
    """TC-OVR-004: Verify final total
    Expected: Total = subtotal + tax (43.18)
    """
    subtotal, tax, total = overview_page.get_subtotal(), overview_page.get_tax(), overview_page.get_total()
    assert round(subtotal + tax, 2) == total
    assert total == expected_totals(SELECTED_PRICES)[2]


def test_overview_cancel(overview_page, driver):
    """TC-OVR-005: Click Cancel
    Expected: Returns to the inventory page
    """
    overview_page.cancel()
    assert InventoryPage(driver).wait_until_loaded().get_title() == "Products"


@pytest.mark.smoke
def test_overview_finish(overview_page, driver):
    """TC-OVR-006: Click Finish
    Expected: Order is completed (checkout-complete page)
    """
    overview_page.finish()
    overview_page.wait_for_url("checkout-complete.html")
    assert "checkout-complete.html" in driver.current_url


@pytest.mark.ui
def test_overview_payment_and_shipping_labels(overview_page):
    """TC-OVR-007: Payment and shipping information labels are displayed
    Expected: Both summary labels are visible
    """
    assert overview_page.summary_labels_visible()


BASKETS = [
    pytest.param(config.PRODUCT_NAMES[:1], id="TC-OVR-008-one-item"),
    pytest.param(config.PRODUCT_NAMES[:3], id="TC-OVR-009-three-items"),
    pytest.param(config.PRODUCT_NAMES, id="TC-OVR-010-all-six-items"),
]


@pytest.mark.data_validation
@pytest.mark.regression
@pytest.mark.parametrize("basket", BASKETS)
def test_totals_for_different_baskets(inventory_page, driver, basket):
    """Subtotal, tax and total are correct for baskets of different sizes
    Steps: Add the basket; go through checkout to the overview
    Expected: Subtotal, tax (8%) and total match the independently calculated values
    """
    from pages.cart_page import CartPage
    from pages.checkout_page import CheckoutPage
    from pages.overview_page import OverviewPage

    inventory_page.add_products(basket)
    inventory_page.open_cart()
    CartPage(driver).wait_until_loaded().proceed_to_checkout()
    checkout = CheckoutPage(driver).wait_until_loaded()
    checkout.submit(**{"first": "Juan", "last": "Dela Cruz", "postal": "6000"})
    overview = OverviewPage(driver).wait_until_loaded()

    subtotal, tax, total = expected_totals([config.PRICE_BY_NAME[n] for n in basket])
    assert overview.get_subtotal() == subtotal
    assert overview.get_tax() == tax
    assert overview.get_total() == total

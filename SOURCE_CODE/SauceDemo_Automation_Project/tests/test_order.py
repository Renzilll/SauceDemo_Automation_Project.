"""Module 6a - Order Completion."""
import pytest

from config import config
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_complete_transaction(complete_page, driver):
    """TC-ORD-001: Complete successful transaction
    Expected: Confirmation page 'Checkout: Complete!' is displayed
    """
    assert "checkout-complete.html" in driver.current_url
    assert complete_page.get_title() == "Checkout: Complete!"


def test_success_message(complete_page):
    """TC-ORD-002: Verify success message
    Expected: 'Thank you for your order!' and the dispatch text are visible
    """
    assert complete_page.get_header() == config.MSG_ORDER_DONE
    assert "Your order has been dispatched" in complete_page.get_message()


def test_back_home(complete_page, driver):
    """TC-ORD-003: Click Back Home
    Expected: Returns to the inventory page
    """
    complete_page.back_home()
    assert InventoryPage(driver).wait_until_loaded().get_title() == "Products"


@pytest.mark.regression
def test_cart_cleared_after_order(complete_page):
    """TC-ORD-006: Cart is emptied after a completed order
    Expected: Cart badge is no longer displayed
    """
    assert not complete_page.cart_badge_present()


@pytest.mark.ui
def test_confirmation_image(complete_page):
    """TC-ORD-007: Confirmation image is displayed
    Expected: The 'pony express' image is visible
    """
    assert complete_page.image_displayed()

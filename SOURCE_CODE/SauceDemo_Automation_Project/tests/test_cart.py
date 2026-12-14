"""Module 3 - Shopping Cart. The `cart_page` fixture opens the cart with Backpack + Bike Light."""
import pytest

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.smoke
def test_open_cart(cart_page):
    """TC-CART-001: Open shopping cart
    Expected: Cart page titled 'Your Cart' is displayed
    """
    assert "cart.html" in cart_page.current_url
    assert cart_page.get_title() == "Your Cart"


@pytest.mark.data_validation
def test_cart_shows_selected_products(cart_page):
    """TC-CART-002: Verify selected products
    Expected: Only the two selected products are listed
    """
    assert cart_page.get_item_names() == config.SELECTED_ITEMS


@pytest.mark.data_validation
def test_cart_product_prices(cart_page):
    """TC-CART-003: Verify product prices
    Expected: Prices in the cart equal the inventory prices
    """
    expected = [config.PRICE_BY_NAME[n] for n in config.SELECTED_ITEMS]
    assert cart_page.get_item_prices() == expected


@pytest.mark.data_validation
def test_cart_quantities(cart_page):
    """TC-CART-008: Verify product quantities
    Expected: Each product has quantity 1 and the badge equals the number of lines
    """
    assert cart_page.get_quantities() == [1] * len(config.SELECTED_ITEMS)
    assert cart_page.get_cart_count() == len(config.SELECTED_ITEMS)


@pytest.mark.positive
def test_remove_product_from_cart(cart_page):
    """TC-CART-004: Remove product from cart
    Steps: Remove the backpack
    Expected: Backpack disappears, other item remains, badge shows 1
    """
    cart_page.remove_item(config.BACKPACK)
    assert cart_page.get_item_names() == [config.BIKE_LIGHT]
    assert cart_page.get_cart_count() == 1


@pytest.mark.positive
def test_remove_all_products(cart_page):
    """TC-CART-005: Remove all products
    Expected: Cart becomes empty and the badge disappears
    """
    cart_page.remove_all()
    assert cart_page.is_empty()
    assert cart_page.get_cart_count() == 0


def test_continue_shopping(cart_page, driver):
    """TC-CART-006: Continue shopping
    Expected: Returns to the inventory page
    """
    cart_page.continue_shopping()
    cart_page.wait_for_url("inventory.html")
    assert "inventory.html" in driver.current_url


@pytest.mark.smoke
def test_proceed_to_checkout(cart_page, driver):
    """TC-CART-007: Proceed to checkout
    Expected: Checkout information page opens
    """
    cart_page.proceed_to_checkout()
    page = CheckoutPage(driver).wait_until_loaded()
    assert page.get_title() == "Checkout: Your Information"


@pytest.mark.regression
def test_cart_persists_after_refresh(cart_page):
    """TC-CART-009: Cart contents survive a refresh
    Steps: Refresh the cart page
    Expected: Same two products are still listed
    """
    cart_page.refresh()
    cart_page.wait_until_loaded()
    assert cart_page.get_item_names() == config.SELECTED_ITEMS


@pytest.mark.regression
def test_cart_keeps_items_when_continue_shopping(cart_page, driver):
    """TC-CART-010: Items stay in the cart after Continue Shopping and re-opening the cart
    Expected: Both products still in the cart
    """
    cart_page.continue_shopping()
    cart_page.wait_for_url("inventory.html")
    from pages.inventory_page import InventoryPage
    InventoryPage(driver).open_cart()
    assert CartPage(driver).wait_until_loaded().get_item_names() == config.SELECTED_ITEMS


@pytest.mark.negative
@pytest.mark.xfail(reason="OBSERVATION: SauceDemo is believed to allow checkout with an empty cart. "
                          "Run, verify, and record in the bug report as a design weakness if it happens.",
                   strict=False)
def test_checkout_blocked_with_empty_cart(login_as, driver):
    """TC-CART-011: Checkout with an empty cart (best-practice expectation)
    Pre: Logged in, no products in the cart
    Steps: Open cart; click Checkout
    Expected: User should not reach the checkout information page
    """
    inventory = login_as().wait_until_loaded()
    inventory.open_cart()
    cart = CartPage(driver).wait_until_loaded()
    cart.proceed_to_checkout()
    assert not cart.is_visible(CheckoutPage.FIRST_NAME, timeout=3)

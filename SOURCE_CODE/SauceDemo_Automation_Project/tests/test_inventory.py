"""Module 2 - Product Inventory."""
import pytest

from config import config


@pytest.mark.smoke
def test_inventory_page_loads(inventory_page):
    """TC-PROD-001: Verify inventory page loading
    Pre: Logged in as standard_user
    Expected: Inventory page with title 'Products' is displayed
    """
    assert "inventory.html" in inventory_page.current_url
    assert inventory_page.get_title() == "Products"


def test_product_count(inventory_page):
    """TC-PROD-002: Verify product count
    Expected: Six products are displayed
    """
    assert inventory_page.product_count() == len(config.PRODUCTS)


@pytest.mark.data_validation
def test_product_names(inventory_page):
    """TC-PROD-003: Verify product names
    Expected: All expected product names are visible
    """
    assert inventory_page.get_product_names() == config.PRODUCT_NAMES


@pytest.mark.data_validation
def test_product_prices(inventory_page):
    """TC-PROD-004: Verify product prices
    Expected: Each product shows its expected price
    """
    assert inventory_page.get_product_prices() == [p for _, p in config.PRODUCTS]


@pytest.mark.smoke
@pytest.mark.positive
def test_add_one_product(inventory_page):
    """TC-PROD-005: Add one product to cart
    Steps: Click 'Add to cart' on the backpack
    Expected: Cart badge displays 1 and the button changes to 'Remove'
    """
    inventory_page.add_to_cart(config.BACKPACK)
    assert inventory_page.get_cart_count() == 1
    assert inventory_page.button_text(config.BACKPACK).lower() == "remove"


@pytest.mark.positive
def test_add_multiple_products(inventory_page):
    """TC-PROD-006: Add multiple products
    Steps: Add three different products
    Expected: Cart badge displays 3
    """
    inventory_page.add_products(config.PRODUCT_NAMES[:3])
    assert inventory_page.get_cart_count() == 3


@pytest.mark.positive
def test_remove_product_from_inventory(inventory_page):
    """TC-PROD-007: Remove product from inventory page
    Steps: Add two products, remove one
    Expected: Cart badge is updated from 2 to 1 and the button returns to 'Add to cart'
    """
    inventory_page.add_products(config.SELECTED_ITEMS)
    inventory_page.remove_from_inventory(config.BACKPACK)
    assert inventory_page.get_cart_count() == 1
    assert inventory_page.button_text(config.BACKPACK).lower() == "add to cart"


SORT_CASES = [
    pytest.param("az", "names", False, id="TC-PROD-008-name-a-to-z"),
    pytest.param("za", "names", True, id="TC-PROD-009-name-z-to-a"),
    pytest.param("lohi", "prices", False, id="TC-PROD-010-price-low-to-high"),
    pytest.param("hilo", "prices", True, id="TC-PROD-011-price-high-to-low"),
]


@pytest.mark.regression
@pytest.mark.parametrize("option,field,reverse", SORT_CASES)
def test_sort_products(inventory_page, option, field, reverse):
    """Sort products with the dropdown
    Steps: Choose the sort option
    Expected: Products are ordered by the chosen rule
    """
    inventory_page.sort_by(option)
    values = (inventory_page.get_product_names() if field == "names"
              else inventory_page.get_product_prices())
    assert values == sorted(values, reverse=reverse)


@pytest.mark.ui
def test_product_descriptions(inventory_page):
    """TC-PROD-012: Verify product descriptions
    Expected: Every product has a non-empty description
    """
    descriptions = inventory_page.get_product_descriptions()
    assert len(descriptions) == len(config.PRODUCTS)
    assert all(d.strip() for d in descriptions)


@pytest.mark.ui
def test_product_images_displayed(inventory_page):
    """TC-PROD-013: Verify product images
    Expected: Every product image is displayed
    """
    assert inventory_page.images_displayed()


@pytest.mark.ui
def test_button_toggle_label(inventory_page):
    """TC-PROD-014: Button label toggles Add to cart <-> Remove
    Expected: Label changes to 'Remove' after adding and back after removing
    """
    name = config.BIKE_LIGHT
    assert inventory_page.button_text(name).lower() == "add to cart"
    inventory_page.add_to_cart(name)
    assert inventory_page.button_text(name).lower() == "remove"
    inventory_page.remove_from_inventory(name)
    assert inventory_page.button_text(name).lower() == "add to cart"


@pytest.mark.regression
def test_cart_badge_persists_after_refresh(inventory_page):
    """TC-PROD-015: Cart badge survives a page refresh
    Steps: Add a product; refresh the browser
    Expected: Cart badge still displays 1
    """
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.refresh()
    inventory_page.wait_until_loaded()
    assert inventory_page.get_cart_count() == 1


def test_product_detail_and_browser_back(inventory_page):
    """TC-PROD-016: Open product detail and navigate back
    Steps: Click a product name; use browser Back
    Expected: Detail page opens, Back returns to the inventory list
    """
    inventory_page.open_product(config.BACKPACK)
    assert "inventory-item.html" in inventory_page.current_url
    inventory_page.back()
    inventory_page.wait_until_loaded()
    assert inventory_page.product_count() == len(config.PRODUCTS)

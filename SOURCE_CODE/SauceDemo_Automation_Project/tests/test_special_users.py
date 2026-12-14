"""Observation tests for SauceDemo's intentionally quirky accounts.

These assert the *expected* (standard_user) behaviour and are marked xfail(strict=False):
 - if the account really misbehaves -> XFAIL  (record it as an observation, screenshot is saved)
 - if it behaves normally           -> XPASS  (record that as well)
The guidelines say to document actual behaviour, not to label every anomaly as a defect.
"""
import time

import pytest

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.complete_page import CompletePage
from pages.overview_page import OverviewPage

PW = config.PASSWORD


def observation(reason):
    return pytest.mark.xfail(reason=f"OBSERVATION: {reason}", strict=False)


@pytest.mark.observation
@observation("problem_user is known to show the same image for every product")
def test_problem_user_unique_product_images(login_as):
    """TC-SPEC-001: problem_user - each product has its own image
    Expected (standard behaviour): all six image sources are different
    """
    inv = login_as("problem_user", PW).wait_until_loaded()
    sources = inv.get_image_sources()
    assert len(set(sources)) == len(sources)


@pytest.mark.observation
@observation("problem_user sorting is known to be unreliable")
def test_problem_user_sort_z_to_a(login_as):
    """TC-SPEC-002: problem_user - sort Z to A
    Expected: names are in reverse alphabetical order
    """
    inv = login_as("problem_user", PW).wait_until_loaded()
    inv.sort_by("za")
    names = inv.get_product_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.observation
@observation("problem_user cart buttons are known to misbehave for some products")
def test_problem_user_add_all_products(login_as):
    """TC-SPEC-003: problem_user - add all six products
    Expected: badge shows 6
    """
    inv = login_as("problem_user", PW).wait_until_loaded()
    inv.add_products(config.PRODUCT_NAMES)
    assert inv.get_cart_count() == len(config.PRODUCT_NAMES)


@pytest.mark.observation
@observation("problem_user checkout form is known to alter field input")
def test_problem_user_last_name_field(login_as, driver):
    """TC-SPEC-004: problem_user - last name field keeps what was typed
    Expected: field value equals 'Dela Cruz'
    """
    inv = login_as("problem_user", PW).wait_until_loaded()
    inv.add_to_cart(config.BACKPACK)
    inv.open_cart()
    CartPage(driver).wait_until_loaded().proceed_to_checkout()
    page = CheckoutPage(driver).wait_until_loaded()
    page.fill_information("Juan", "Dela Cruz", "6000")
    assert page.last_name_value() == "Dela Cruz"


@pytest.mark.observation
@observation("error_user is known to raise errors during cart/checkout actions")
def test_error_user_full_purchase(login_as, driver):
    """TC-SPEC-005: error_user - complete a purchase
    Expected: confirmation page 'Thank you for your order!'
    """
    inv = login_as("error_user", PW).wait_until_loaded()
    inv.add_products(config.SELECTED_ITEMS)
    inv.open_cart()
    CartPage(driver).wait_until_loaded().proceed_to_checkout()
    CheckoutPage(driver).wait_until_loaded().submit("Juan", "Dela Cruz", "6000")
    OverviewPage(driver).wait_until_loaded().finish()
    assert CompletePage(driver).wait_until_loaded().get_header() == config.MSG_ORDER_DONE


@pytest.mark.observation
def test_performance_glitch_user_login_time(login_as):
    """TC-SPEC-006: performance_glitch_user - measure login time
    Expected: Inventory is reached within the explicit-wait timeout; duration is printed
    for the report (observation, not a pass/fail on speed)
    """
    start = time.perf_counter()
    inv = login_as("performance_glitch_user", PW).wait_until_loaded()
    elapsed = time.perf_counter() - start
    print(f"\n[performance_glitch_user] login -> inventory took {elapsed:.2f}s")
    assert inv.get_title() == "Products"


@pytest.mark.observation
@observation("visual_user is known to show visual/price inconsistencies")
def test_visual_user_prices(login_as):
    """TC-SPEC-007: visual_user - product prices
    Expected: prices equal the standard catalogue prices
    """
    inv = login_as("visual_user", PW).wait_until_loaded()
    assert inv.get_product_prices() == [p for _, p in config.PRODUCTS]

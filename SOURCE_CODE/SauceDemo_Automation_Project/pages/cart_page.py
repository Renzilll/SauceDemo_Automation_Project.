from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage
from utilities.helpers import parse_money


class CartPage(BasePage):
    PATH = config.CART_PATH

    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    QUANTITIES = (By.CSS_SELECTOR, ".cart_item .cart_quantity")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, ".cart_item button")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def wait_until_loaded(self):
        self.wait_for_url("cart.html")
        self.find_visible(self.TITLE)
        return self

    def get_title(self):
        return self.get_text(self.TITLE)

    def get_item_names(self):
        return [e.text for e in self.find_all_now(self.NAMES)]

    def get_item_prices(self):
        return [parse_money(e.text) for e in self.find_all_now(self.PRICES)]

    def get_quantities(self):
        return [int(e.text) for e in self.find_all_now(self.QUANTITIES)]

    def item_count(self):
        return len(self.find_all_now(self.ITEMS))

    def is_empty(self):
        return self.item_count() == 0

    def get_cart_count(self):
        badge = self.find_all_now(self.CART_BADGE)
        return int(badge[0].text) if badge else 0

    def remove_item(self, name):
        locator = (By.XPATH, f"//div[@class='cart_item'][.//div[contains(@class,'inventory_item_name')]"
                             f"[normalize-space()='{name}']]//button")
        self.click(locator)
        self.wait.until(lambda d: name not in self.get_item_names())

    def remove_all(self):
        while self.item_count():
            before = self.item_count()
            self.find_all_now(self.REMOVE_BUTTONS)[0].click()
            self.wait.until(lambda d: self.item_count() < before)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT)

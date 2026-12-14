from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from config import config
from pages.base_page import BasePage
from utilities.helpers import parse_money


class InventoryPage(BasePage):
    PATH = config.INVENTORY_PATH

    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    DESCRIPTIONS = (By.CSS_SELECTOR, ".inventory_item_desc")
    IMAGES = (By.CSS_SELECTOR, ".inventory_item_img img")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    RESET_LINK = (By.ID, "reset_sidebar_link")
    DETAIL_NAME = (By.CSS_SELECTOR, ".inventory_details_name")

    @staticmethod
    def _button_xpath(name):
        return (By.XPATH,
                f"//div[@class='inventory_item'][.//div[contains(@class,'inventory_item_name')]"
                f"[normalize-space()='{name}']]//button")

    # ---- state ------------------------------------------------------
    def wait_until_loaded(self):
        self.wait_for_url("inventory.html")
        self.find_visible(self.TITLE)
        return self

    def get_title(self):
        return self.get_text(self.TITLE)

    def get_product_names(self):
        return [e.text for e in self.find_all(self.NAMES)]

    def get_product_prices(self):
        return [parse_money(e.text) for e in self.find_all(self.PRICES)]

    def get_product_descriptions(self):
        return [e.text for e in self.find_all(self.DESCRIPTIONS)]

    def get_image_sources(self):
        return [e.get_attribute("src") for e in self.find_all(self.IMAGES)]

    def images_displayed(self):
        return all(e.is_displayed() for e in self.find_all(self.IMAGES))

    def product_count(self):
        return len(self.find_all(self.ITEMS))

    def get_cart_count(self):
        badge = self.find_all_now(self.CART_BADGE)
        return int(badge[0].text) if badge else 0

    def button_text(self, name):
        return self.find_visible(self._button_xpath(name)).text

    # ---- actions ----------------------------------------------------
    def add_to_cart(self, name):
        self.click(self._button_xpath(name))
        self.wait.until(lambda d: self.button_text(name).lower() == "remove")

    def add_products(self, names):
        for name in names:
            self.add_to_cart(name)

    def remove_from_inventory(self, name):
        self.click(self._button_xpath(name))
        self.wait.until(lambda d: self.button_text(name).lower() == "add to cart")

    def sort_by(self, option):
        """option: az | za | lohi | hilo"""
        Select(self.find_visible(self.SORT_DROPDOWN)).select_by_value(option)

    def open_product(self, name):
        self.click((By.XPATH, f"//div[contains(@class,'inventory_item_name')][normalize-space()='{name}']"))
        self.find_visible(self.DETAIL_NAME)

    def open_cart(self):
        self.click(self.CART_LINK)

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def logout(self):
        self.open_menu()
        self.click(self.LOGOUT_LINK)

    def reset_app_state(self):
        self.open_menu()
        self.click(self.RESET_LINK)

"""Central configuration and shared test data for the SauceDemo framework."""

BASE_URL = "https://www.saucedemo.com/"
BROWSER = "chrome"          # overridden by --browser
TIMEOUT = 10                # seconds for every explicit wait
HUMAN_TYPING = False        # type one character at a time (set with --human)
SLOW_MO = 0                 # demo pause (seconds) after each click/typing; set with --slow 2

USERNAME = "standard_user"
PASSWORD = "secret_sauce"
SPECIAL_USERS = ["problem_user", "performance_glitch_user", "error_user", "visual_user"]
LOCKED_USER = "locked_out_user"

TAX_RATE = "0.08"           # 8% tax used by SauceDemo (string -> Decimal)

# Relative paths
LOGIN_PATH = ""
INVENTORY_PATH = "inventory.html"
CART_PATH = "cart.html"
CHECKOUT_ONE_PATH = "checkout-step-one.html"
CHECKOUT_TWO_PATH = "checkout-step-two.html"
CHECKOUT_COMPLETE_PATH = "checkout-complete.html"

# Catalogue (name, price) in default A-Z order
PRODUCTS = [
    ("Sauce Labs Backpack", 29.99),
    ("Sauce Labs Bike Light", 9.99),
    ("Sauce Labs Bolt T-Shirt", 15.99),
    ("Sauce Labs Fleece Jacket", 49.99),
    ("Sauce Labs Onesie", 7.99),
    ("Test.allTheThings() T-Shirt (Red)", 15.99),
]
PRODUCT_NAMES = [n for n, _ in PRODUCTS]
PRICE_BY_NAME = dict(PRODUCTS)

BACKPACK = PRODUCT_NAMES[0]
BIKE_LIGHT = PRODUCT_NAMES[1]
SELECTED_ITEMS = [BACKPACK, BIKE_LIGHT]     # default basket used by cart/checkout tests

CUSTOMER = {"first": "Juan", "last": "Dela Cruz", "postal": "6000"}

# Expected messages
ERR_INVALID_LOGIN = "Epic sadface: Username and password do not match any user in this service"
ERR_USERNAME_REQUIRED = "Epic sadface: Username is required"
ERR_PASSWORD_REQUIRED = "Epic sadface: Password is required"
ERR_LOCKED_OUT = "Epic sadface: Sorry, this user has been locked out."
ERR_FIRST_NAME = "Error: First Name is required"
ERR_LAST_NAME = "Error: Last Name is required"
ERR_POSTAL = "Error: Postal Code is required"
MSG_ORDER_DONE = "Thank you for your order!"


def err_not_logged_in(path: str) -> str:
    return f"Epic sadface: You can only access '/{path}' when you are logged in."

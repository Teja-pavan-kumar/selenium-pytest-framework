from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):

    # Locators
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")

    def add_product_to_cart(self, product_id="sauce-labs-backpack"):
        add_button = (By.ID, f"add-to-cart-{product_id}")
        self.wait_and_click(add_button)

    def go_to_cart(self):
        self.wait_and_click(self.CART_BUTTON)

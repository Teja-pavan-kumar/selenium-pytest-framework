from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):

    # Locators
    CHECKOUT_BUTTON = (By.ID, "checkout")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUCCESS_MESSAGE = (By.XPATH, "//h2[text()='Thank you for your order!']")

    def start_checkout(self):
        self.wait_and_click(self.CHECKOUT_BUTTON)

    def fill_checkout_info(self, first_name, last_name, postal_code):
        self.wait_and_send_keys(self.FIRST_NAME_INPUT, first_name)
        self.wait_and_send_keys(self.LAST_NAME_INPUT, last_name)
        self.wait_and_send_keys(self.POSTAL_CODE_INPUT, postal_code)
        self.wait_and_click(self.CONTINUE_BUTTON)

    def finish_checkout(self):
        self.wait_and_click(self.FINISH_BUTTON)

    def is_checkout_successful(self):
        return self.wait_for_element(self.SUCCESS_MESSAGE) is not None

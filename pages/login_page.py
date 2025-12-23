from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    INVENTORY_CONTAINER = (By.CLASS_NAME, "inventory_list")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message-container")  # optional

    def login(self, username, password):
        self.wait_and_send_keys(self.USERNAME_INPUT, username)
        self.wait_and_send_keys(self.PASSWORD_INPUT, password)
        self.wait_and_click(self.LOGIN_BUTTON)

    def wait_for_login_result(self, timeout=15):
        try:
            self.wait_for_element(self.INVENTORY_CONTAINER, timeout)
            return True
        except:
            return False

    def is_login_successful(self):
        return self.wait_for_element(self.INVENTORY_CONTAINER) is not None

import json
from pathlib import Path
import pytest
from pages.login_page import LoginPage

# Load config
BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config.json"

with open(CONFIG_PATH) as f:
    config = json.load(f)

users = config["users"]

@pytest.mark.parametrize("username,password", users.items())
def test_login(driver, username, password):
    """Login test for multiple users from config.json"""
    driver.get(config["url"])
    login_page = LoginPage(driver)
    login_page.login(username, password)
    assert login_page.wait_for_login_result(timeout=15), f"Login failed for {username}"

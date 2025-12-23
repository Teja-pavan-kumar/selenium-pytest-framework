import pytest
from faker import Faker
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

fake = Faker()

# Config
config = {
    "url": "https://www.saucedemo.com"
}

username = "standard_user"
password = "secret_sauce"

@pytest.mark.parametrize("username,password", [(username, password)])
def test_full_checkout(driver, username, password):
    print("Step 1: Navigate to site")
    driver.get(config["url"])

    print(f"Step 2: Login as {username}")
    login_page = LoginPage(driver)
    login_page.login(username, password)
    assert login_page.wait_for_login_result(timeout=15), "Login failed"

    print("Step 3: Add product to cart and go to cart")
    inventory = InventoryPage(driver)
    inventory.add_product_to_cart("sauce-labs-backpack")
    inventory.go_to_cart()

    print("Step 4: Start checkout")
    checkout = CheckoutPage(driver)
    checkout.start_checkout()

    first_name = fake.first_name()
    last_name = fake.last_name()
    postcode = fake.postcode()
    print(f"Step 5: Fill checkout info: {first_name} {last_name}, {postcode}")
    checkout.fill_checkout_info(first_name, last_name, postcode)

    print("Step 6: Finish checkout")
    checkout.finish_checkout()

    print("Step 7: Verify success message")
    assert checkout.is_checkout_successful(), "Checkout not successful"

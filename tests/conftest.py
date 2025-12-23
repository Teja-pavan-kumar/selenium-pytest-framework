import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

# Fixture for Chrome driver
@pytest.fixture()
def driver(request):
    options = Options()
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    # options.add_argument("--headless")  # Uncomment for headless testing

    # Disable Chrome password manager popups
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    # Attach driver to the request, so it can be accessed in hooks
    request.cls.driver = driver
    yield driver
    driver.quit()

# Hook to capture screenshot on failure
@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # We only want to take action on actual test call failures
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Ensure screenshots directory exists
            screenshots_dir = os.path.join(os.getcwd(), "screenshots")
            if not os.path.exists(screenshots_dir):
                os.makedirs(screenshots_dir)

            # Filename based on test nodeid
            file_name = rep.nodeid.replace("::", "_").replace("/", "_") + ".png"
            file_path = os.path.join(screenshots_dir, file_name)

            # Capture screenshot
            driver.save_screenshot(file_path)
            print(f"\nScreenshot saved to {file_path}")

import os
import json
import pytest
from utils.driver_factory import DriverFactory
from utils.logger import get_logger

logger = get_logger(__name__)

def load_config():
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "config.json")
    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        logger.warning("Config file not found, using fallback configuration.")
        return {
            "browser": "chrome",
            "headless": "true",
            "environment": "test",
            "base_url_sauce": "https://www.saucedemo.com/",
            "base_url_search": "https://www.wikipedia.org/"
        }

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=None, help="Browser name (chrome or edge)")
    parser.addoption("--headless", action="store", default=None, help="Run browser in headless mode (true or false)")

@pytest.fixture(scope="function")
def driver(request):
    config = load_config()
    
    # Read from pytest commandline options, fallback to config file
    cli_browser = request.config.getoption("--browser")
    cli_headless = request.config.getoption("--headless")
    
    browser_name = cli_browser if cli_browser is not None else config.get("browser", "chrome")
    
    if cli_headless is not None:
        headless = cli_headless.lower() == "true"
    else:
        # if the config value is a string or boolean, let's parse it correctly
        val = config.get("headless", True)
        if isinstance(val, str):
            headless = val.lower() == "true"
        else:
            headless = bool(val)

    logger.info(f"Setting up driver for test: {request.node.name}")
    _driver = DriverFactory.get_driver(browser_name=browser_name, headless=headless)
    
    yield _driver
    
    logger.info(f"Tearing down driver for test: {request.node.name}")
    try:
        _driver.quit()
    except Exception as e:
        logger.error(f"Error while quitting driver: {e}")

@pytest.fixture(scope="session")
def base_urls():
    return load_config()

# Capture screenshot automatically on test failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    
    # Check if the test failed during setup, call, or teardown
    if rep.when == "call" and rep.failed:
        try:
            # Check if driver fixture is present
            if "driver" in item.fixturenames:
                driver_fixture = item.funcargs["driver"]
                screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports", "screenshots")
                os.makedirs(screenshots_dir, exist_ok=True)
                
                # Sanitize filename
                node_name = item.nodeid.replace("::", "_").replace("/", "_").replace(".py", "")
                screenshot_path = os.path.join(screenshots_dir, f"{node_name}.png")
                driver_fixture.save_screenshot(screenshot_path)
                logger.info(f"Test failed. Saved screenshot to: {screenshot_path}")
        except Exception as e:
            logger.error(f"Failed to capture screenshot on test failure: {e}")

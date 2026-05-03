import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.test_data import TestData

@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login(driver, base_urls):
    """Verify standard user can log in successfully."""
    login_page = LoginPage(driver)
    login_page.open_url(base_urls["base_url_sauce"])
    
    login_page.login(TestData.VALID_USER, TestData.VALID_PASSWORD)
    inventory_page = InventoryPage(driver)
    
    assert driver.current_url.endswith("/inventory.html"), "Should navigate to inventory page after successful login"

@pytest.mark.smoke
@pytest.mark.regression
def test_valid_logout(driver, base_urls):
    """Verify logged in user can log out successfully."""
    login_page = LoginPage(driver)
    login_page.open_url(base_urls["base_url_sauce"])
    
    login_page.login(TestData.VALID_USER, TestData.VALID_PASSWORD)
    inventory_page = InventoryPage(driver)
    
    inventory_page.logout()
    assert login_page.is_login_button_displayed(), "Login button should be visible on redirect"
    assert driver.current_url == base_urls["base_url_sauce"], "Should be redirected to the base login page URL"

@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error", [
    (TestData.INVALID_USER, TestData.VALID_PASSWORD, TestData.LOGIN_ERROR_MISMATCH),
    (TestData.VALID_USER, TestData.INVALID_PASSWORD, TestData.LOGIN_ERROR_MISMATCH),
    (TestData.LOCKED_OUT_USER, TestData.VALID_PASSWORD, TestData.LOGIN_ERROR_LOCKED),
    ("", TestData.VALID_PASSWORD, "Epic sadface: Username is required"),
    (TestData.VALID_USER, "", "Epic sadface: Password is required")
])
def test_invalid_login_parameters(driver, base_urls, username, password, expected_error):
    """Verify proper error messages are displayed for invalid and empty inputs."""
    login_page = LoginPage(driver)
    login_page.open_url(base_urls["base_url_sauce"])
    
    login_page.login(username, password)
    error_text = login_page.get_error_message()
    
    assert expected_error in error_text, f"Expected error '{expected_error}' to match actual error '{error_text}'"

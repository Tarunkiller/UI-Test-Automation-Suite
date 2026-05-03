import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from test_data.test_data import TestData

@pytest.fixture(scope="function")
def authenticated_inventory_page(driver, base_urls):
    """Prerequisite fixture to login standard user and navigate to checkout."""
    login_page = LoginPage(driver)
    login_page.open_url(base_urls["base_url_sauce"])
    login_page.login(TestData.VALID_USER, TestData.VALID_PASSWORD)
    
    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.click_shopping_cart()
    
    checkout_page = CheckoutPage(driver)
    checkout_page.click_checkout()
    return checkout_page

@pytest.mark.regression
def test_form_validation_missing_firstname(authenticated_inventory_page):
    """Verify first name required validation error."""
    checkout_page = authenticated_inventory_page
    checkout_page.fill_checkout_form(first_name="", last_name="Doe", postal_code="12345")
    
    error = checkout_page.get_error_message()
    assert TestData.CHECKOUT_ERROR_FIRSTNAME in error, "Error about First Name should be shown"

@pytest.mark.regression
def test_form_validation_missing_lastname(authenticated_inventory_page):
    """Verify last name required validation error."""
    checkout_page = authenticated_inventory_page
    checkout_page.fill_checkout_form(first_name="John", last_name="", postal_code="12345")
    
    error = checkout_page.get_error_message()
    assert TestData.CHECKOUT_ERROR_LASTNAME in error, "Error about Last Name should be shown"

@pytest.mark.regression
def test_form_validation_missing_postal_code(authenticated_inventory_page):
    """Verify postal code required validation error."""
    checkout_page = authenticated_inventory_page
    checkout_page.fill_checkout_form(first_name="John", last_name="Doe", postal_code="")
    
    error = checkout_page.get_error_message()
    assert TestData.CHECKOUT_ERROR_POSTALCODE in error, "Error about Postal Code should be shown"

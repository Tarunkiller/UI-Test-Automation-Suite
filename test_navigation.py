import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.test_data import TestData

@pytest.mark.smoke
@pytest.mark.regression
def test_cart_badge_updates_on_addition_and_removal(driver, base_urls):
    """Verify shopping cart badge count updates when items are added and removed."""
    login_page = LoginPage(driver)
    login_page.open_url(base_urls["base_url_sauce"])
    login_page.login(TestData.VALID_USER, TestData.VALID_PASSWORD)
    
    inventory_page = InventoryPage(driver)
    
    # Assert cart starts empty
    assert inventory_page.get_cart_badge_count() == "0", "Initial cart badge count should be 0"
    
    # Add item and verify badge
    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_badge_count() == "1", "Cart badge count should update to 1 after addition"
    
    # Remove item and verify badge
    inventory_page.remove_backpack_from_cart()
    assert inventory_page.get_cart_badge_count() == "0", "Cart badge count should go back to 0 after removal"

@pytest.mark.regression
def test_sort_products_dropdown(driver, base_urls):
    """Verify products sorting functionality does not cause crash or redirect."""
    login_page = LoginPage(driver)
    login_page.open_url(base_urls["base_url_sauce"])
    login_page.login(TestData.VALID_USER, TestData.VALID_PASSWORD)
    
    inventory_page = InventoryPage(driver)
    
    inventory_page.sort_products_by("za")
    assert "/inventory.html" in driver.current_url, "Should remain on inventory page when filtering"
    
    inventory_page.sort_products_by("lohi")
    assert "/inventory.html" in driver.current_url, "Should remain on inventory page when filtering"

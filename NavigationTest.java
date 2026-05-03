package tests;

import org.testng.Assert;
import org.testng.annotations.Test;
import pages.LoginPage;
import pages.InventoryPage;
import utils.ConfigReader;

public class NavigationTest extends BaseTest {

    @Test(groups = {"smoke", "regression"})
    public void testCartBadgeUpdates() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.openUrl(ConfigReader.getProperty("baseUrlSauce"));
        loginPage.login("standard_user", "secret_sauce");

        InventoryPage inventoryPage = new InventoryPage(driver);
        Assert.assertEquals(inventoryPage.getCartBadgeCount(), "0", "Initial cart count should be 0");

        inventoryPage.addBackpackToCart();
        Assert.assertEquals(inventoryPage.getCartBadgeCount(), "1", "Cart count should be 1 after addition");

        inventoryPage.removeBackpackFromCart();
        Assert.assertEquals(inventoryPage.getCartBadgeCount(), "0", "Cart count should be 0 after removal");
    }

    @Test(groups = {"regression"})
    public void testSortProductsDropdown() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.openUrl(ConfigReader.getProperty("baseUrlSauce"));
        loginPage.login("standard_user", "secret_sauce");

        InventoryPage inventoryPage = new InventoryPage(driver);
        inventoryPage.sortProductsBy("za");

        Assert.assertTrue(driver.getCurrentUrl().contains("/inventory.html"), "Should stay on inventory page");
    }
}

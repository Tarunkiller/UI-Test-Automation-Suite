package tests;

import org.testng.Assert;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;
import pages.CheckoutPage;
import pages.LoginPage;
import pages.InventoryPage;
import utils.ConfigReader;

public class FormTest extends BaseTest {
    private CheckoutPage checkoutPage;

    @BeforeMethod(alwaysRun = true)
    public void authenticateAndNavigateToCheckout() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.openUrl(ConfigReader.getProperty("baseUrlSauce"));
        loginPage.login("standard_user", "secret_sauce");

        InventoryPage inventoryPage = new InventoryPage(driver);
        inventoryPage.addBackpackToCart();
        inventoryPage.clickShoppingCart();

        checkoutPage = new CheckoutPage(driver);
        checkoutPage.clickCheckout();
    }

    @Test(groups = {"regression"})
    public void testFormValidationMissingFirstname() {
        checkoutPage.fillCheckoutForm("", "Doe", "12345");
        String error = checkoutPage.getErrorMessage();
        Assert.assertTrue(error.contains("First Name is required"), "Error message should mention First Name");
    }

    @Test(groups = {"regression"})
    public void testFormValidationMissingLastname() {
        checkoutPage.fillCheckoutForm("John", "", "12345");
        String error = checkoutPage.getErrorMessage();
        Assert.assertTrue(error.contains("Last Name is required"), "Error message should mention Last Name");
    }

    @Test(groups = {"regression"})
    public void testFormValidationMissingPostalCode() {
        checkoutPage.fillCheckoutForm("John", "Doe", "");
        String error = checkoutPage.getErrorMessage();
        Assert.assertTrue(error.contains("Postal Code is required"), "Error message should mention Postal Code");
    }
}

package pages;

import locators.Locators;
import org.openqa.selenium.WebDriver;

public class InventoryPage extends BasePage {
    public InventoryPage(WebDriver driver) {
        super(driver);
    }

    public void logout() {
        clickElement(Locators.InventoryPage.MENU_BUTTON);
        try {
            Thread.sleep(1000);
        } catch (InterruptedException e) {
            e.printStackTrace();
        }
        clickElementJs(Locators.InventoryPage.LOGOUT_LINK);
    }

    public void addBackpackToCart() {
        clickElement(Locators.InventoryPage.ADD_TO_CART_BACKPACK);
    }

    public void removeBackpackFromCart() {
        clickElement(Locators.InventoryPage.REMOVE_FROM_CART_BACKPACK);
    }

    public String getCartBadgeCount() {
        if (isElementPresent(Locators.InventoryPage.SHOPPING_CART_BADGE)) {
            return getElementText(Locators.InventoryPage.SHOPPING_CART_BADGE);
        }
        return "0";
    }

    public void clickShoppingCart() {
        clickElement(Locators.InventoryPage.SHOPPING_CART_LINK);
    }

    public void sortProductsBy(String value) {
        selectDropdownByValue(Locators.InventoryPage.PRODUCT_SORT_DROPDOWN, value);
    }
}

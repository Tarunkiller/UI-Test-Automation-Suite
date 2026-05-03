package locators;

import org.openqa.selenium.By;

public class Locators {
    public static class LoginPage {
        public static final By USERNAME_FIELD = By.id("user-name");
        public static final By PASSWORD_FIELD = By.id("password");
        public static final By LOGIN_BUTTON = By.id("login-button");
        public static final By ERROR_MESSAGE = By.cssSelector("[data-test='error']");
    }

    public static class InventoryPage {
        public static final By MENU_BUTTON = By.id("react-burger-menu-btn");
        public static final By LOGOUT_LINK = By.id("logout_sidebar_link");
        public static final By PRODUCT_SORT_DROPDOWN = By.className("product_sort_container");
        public static final By ADD_TO_CART_BACKPACK = By.id("add-to-cart-sauce-labs-backpack");
        public static final By REMOVE_FROM_CART_BACKPACK = By.id("remove-sauce-labs-backpack");
        public static final By SHOPPING_CART_LINK = By.className("shopping_cart_link");
        public static final By SHOPPING_CART_BADGE = By.className("shopping_cart_badge");
    }

    public static class CheckoutPage {
        public static final By CHECKOUT_BUTTON = By.id("checkout");
        public static final By FIRST_NAME_FIELD = By.id("first-name");
        public static final By LAST_NAME_FIELD = By.id("last-name");
        public static final By POSTAL_CODE_FIELD = By.id("postal-code");
        public static final By CONTINUE_BUTTON = By.id("continue");
        public static final By ERROR_MESSAGE = By.cssSelector("[data-test='error']");
    }

    public static class SearchPage {
        public static final By SEARCH_INPUT = By.name("search");
        public static final By SEARCH_SUBMIT_BUTTON = By.cssSelector("button.pure-button.pure-button-primary-progressive");
        public static final By WIKI_PAGE_HEADING = By.id("firstHeading");
    }
}

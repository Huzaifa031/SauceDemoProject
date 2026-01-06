import pytest
from utils.driver_factory import get_driver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

def test_full_saucedemo_flow(driver):
    driver.get("https://www.saucedemo.com")
    
    # Login
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    # Add products
    inventory = InventoryPage(driver)
    inventory.add_products()
    inventory.go_to_cart()

    # Checkout
    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_details("Huzaifa", "Saleem", "3244")
    checkout.finish_order()

    # Verify order success
    success_msg = driver.find_element(By.CLASS_NAME, "complete-header").text

    assert "THANK YOU FOR YOUR ORDER" in success_msg.upper()

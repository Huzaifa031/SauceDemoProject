import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.driver_factory import get_driver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

def test_complete_checkout(driver):
    driver.get("https://www.saucedemo.com")

    # Login
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    # Wait until inventory page loads
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
    )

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
    success_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    ).text

    assert "THANK YOU FOR YOUR ORDER" in success_msg.upper()

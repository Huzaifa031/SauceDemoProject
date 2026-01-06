from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.ADD_TSHIRT = (By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
        self.CART_ICON = (By.ID, "shopping_cart_container")

    def add_products(self):
        self.driver.find_element(*self.ADD_BACKPACK).click()
        self.driver.find_element(*self.ADD_TSHIRT).click()

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()

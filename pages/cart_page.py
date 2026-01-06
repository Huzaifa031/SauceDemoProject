from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.CHECKOUT_BTN = (By.ID, "checkout")

    def checkout(self):
        self.driver.find_element(*self.CHECKOUT_BTN).click()

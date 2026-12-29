"""Selenium end-to-end example for the checkout flow.

Run with: python -m unittest tests.test_checkout_flow -v
Set BASE_URL to a real environment first; without it the tests skip so the
suite stays green in CI where no browser is installed.
"""
import os
import unittest

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False

BASE_URL = os.environ.get("BASE_URL", "")


@unittest.skipUnless(SELENIUM_AVAILABLE, "selenium is not installed")
@unittest.skipUnless(BASE_URL, "BASE_URL is not set")
class TestCheckoutFlow(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)
        self.driver.get(f"{BASE_URL}/checkout")

    def tearDown(self):
        self.driver.quit()

    def test_empty_cart_blocks_checkout(self):
        """TC-01"""
        message = self.driver.find_element(By.CSS_SELECTOR, ".cart-empty").text
        self.assertIn("empty", message.lower())
        confirm = self.driver.find_element(By.ID, "confirm-order")
        self.assertFalse(confirm.is_enabled())

    def test_valid_delivery_details_are_accepted(self):
        """TC-02"""
        self.driver.find_element(By.ID, "name").send_keys("Youssef Ahmed")
        self.driver.find_element(By.ID, "phone").send_keys("01011672800")
        self.driver.find_element(By.ID, "address").send_keys("Cairo")
        self.driver.find_element(By.ID, "confirm-order").click()
        confirmation = self.driver.find_element(By.CSS_SELECTOR, ".order-number").text
        self.assertTrue(confirmation.startswith("ORD-"))

    def test_invalid_phone_is_rejected(self):
        """TC-03"""
        phone = self.driver.find_element(By.ID, "phone")
        phone.send_keys("123")
        phone.send_keys(Keys.TAB)
        error = self.driver.find_element(By.CSS_SELECTOR, ".field-error").text
        self.assertIn("phone", error.lower())


if __name__ == "__main__":
    unittest.main()

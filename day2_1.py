from selenium import webdriver
from selenium.webdriver.common.by import By
import unittest
import time

class SauceDemoLoginTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")

    def test_valid_login(self):
        driver = self.driver

        # Enter username and password
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        # Click Login button
        driver.find_element(By.ID, "login-button").click()
        time.sleep(2)

        # Verify login success (check page title or product element)
        products_title = driver.find_element(By.CLASS_NAME, "title").text
        self.assertEqual(products_title, "Products", "❌ Login failed!")

        print("✅ Valid login test passed!")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
1
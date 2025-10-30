from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Start Chrome
driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()

# Enter username and password
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

# Click login button (correct locator)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

# Get login message
message = driver.find_element(By.ID, "flash").text
print("Message:", message)

time.sleep(3)
driver.quit()

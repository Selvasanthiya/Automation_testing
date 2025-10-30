from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Start Chrome
driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/checkboxes")
driver.maximize_window()

# Locate checkboxes
checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

# Select unchecked checkboxes
for i, cb in enumerate(checkboxes, start=1):
    if not cb.is_selected():
        cb.click()
    print(f"Checkbox {i} checked:", cb.is_selected())

time.sleep(5)
driver.quit()

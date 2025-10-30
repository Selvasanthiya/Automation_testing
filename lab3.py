from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch browser
driver = webdriver.Chrome()

# Open Google
driver.get("https://duckduckgo.com/")

# Locate the search box by NAME (q)
input_el = driver.find_element(By.NAME, "q")

# Clear, type, and submit
input_el.clear()
input_el.send_keys("selenium tutorilas ")
input_el.submit()

# Wait for results to load
time.sleep(10)

# Assert the query exists in the page source
assert "selenium tutorials" in driver.page_source

print("Test Passed: Search results loaded for 'selenium tutorilas'.")

driver.quit()

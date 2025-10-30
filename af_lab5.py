from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Start Chrome
driver = webdriver.Chrome()
driver.get("https://www.google.com")
driver.maximize_window()

# Pause to let page load
time.sleep(2)

# Take a screenshot of the full page
driver.save_screenshot("google_full.png")
print("Full page screenshot saved as google_full.png")

# Locate the search box element
search_box = driver.find_element(By.NAME, "q")

# Take screenshot of the search box only
search_box.screenshot("google_searchbox.png")
print("Search box screenshot saved as google_searchbox.png")

# Close the browser
time.sleep(3)
driver.quit()

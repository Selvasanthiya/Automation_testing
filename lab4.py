from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch browser
driver = webdriver.Chrome()

# Open a test page (you can replace with your app URL)
driver.get("https://www.w3schools.com/html/html_links.asp")

# Locate the "More information" link by XPath
btn = driver.find_element(By.XPATH, "//a[contains(text(),'More information')]")

# Get its href value
href = btn.get_attribute("href")
print("Link href:", href)

# Click the link
btn.click()

time.sleep(3)  # Wait to see the result

driver.quit()

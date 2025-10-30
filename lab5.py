from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch browser
driver = webdriver.Chrome()

# Example page (replace with your test app)
driver.get("https://www.flipkart.com/login")

# --------------------------
# IMPLICIT WAIT (applies globally)
# --------------------------
driver.implicitly_wait(10)  # wait up to 10 sec for every element

# Example: find username input
username = driver.find_element(By.NAME, "santhiya")
username.send_keys("test_user")

password = driver.find_element(By.NAME, "1234")
password.send_keys("test_password")

# --------------------------
# EXPLICIT WAIT (applies only when called)
# --------------------------
try:
    # wait until login button is clickable
    element = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]"))
    )
    assert element.is_displayed()
    element.click()
    print("✅ Login button clicked successfully")
except Exception as e:
    print("❌ Error:", e)

time.sleep(30)
driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import time

# driver = webdriver.Chrome()
# driver.get("https://www.amazon.in/")

# search_box = driver.find_element(By.ID, "twotabsearchtextbox")
# search_box.send_keys("laptop")
# search_box.send_keys(Keys.RETURN)

# time.sleep(10)

# products = driver.find_elements(By.CSS_SELECTOR, "span.a-size-medium.a-color-base.a-text-normal")[:5]
# for idx, product in enumerate(products, start=1):
#     print(f"{idx}. {product.text}")

# driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")

# Wait for search box to appear
search_box = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)
search_box.send_keys("laptop")
search_box.send_keys(Keys.RETURN)

# Wait for products to load
products = WebDriverWait(driver, 5).until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "span.a-size-medium.a-color-base.a-text-normal")
    )
)

# Print first 5 products
for idx, product in enumerate(products[:5], start=1):
    print(f"{idx}. {product.text}")

driver.quit()
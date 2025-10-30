



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Start Chrome
driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/dropdown")
driver.maximize_window()

# Locate dropdown
dropdown = Select(driver.find_element(By.ID, "dropdown"))

# Select "Option 1" automatically
dropdown.select_by_visible_text("Option 1")

# Inject JS to display selection on the page
selected_option = dropdown.first_selected_option.text
driver.execute_script(f"""
    let msg = document.createElement('h2');
    msg.style.color = 'green';
    msg.innerText = 'Selected Option: {selected_option}';
    document.body.appendChild(msg);
""")

# Pause to see result
time.sleep(5)

# Select "Option 2" automatically
dropdown.select_by_visible_text("Option 2")

# Update message dynamically on the page
selected_option = dropdown.first_selected_option.text
driver.execute_script(f"""
    document.querySelector('h2').innerText = 'Selected Option: {selected_option}';
""")

time.sleep(5)
driver.quit()

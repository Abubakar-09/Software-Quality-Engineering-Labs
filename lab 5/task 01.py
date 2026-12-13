from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()

driver.get("https://demoqa.com/dynamic-properties")

wait = WebDriverWait(driver, 10)

enable_after_btn = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

enable_after_btn.click()

print("Clicked 'Will enable 5 seconds' button.")
visible_after_btn = wait.until(
    EC.visibility_of_element_located((By.ID, "visibleAfter"))
)

visible_after_btn.click()

print("Clicked 'Visible After 5 Seconds' button.")

driver.quit()
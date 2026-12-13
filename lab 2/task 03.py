import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
print("Number of text inputs:", len(text_inputs))

for item in text_inputs:
    attr_val = item.get_attribute("name") or item.get_attribute("id") or "no name/id"
    print("Input identifier:", attr_val)

driver.quit()
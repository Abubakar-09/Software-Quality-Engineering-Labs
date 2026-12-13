import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

user_by_id = driver.find_element(By.ID, "username")
print("Found username using ID")

user_by_name = driver.find_element(By.NAME, "username")
print("Found username using NAME")

user_by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
print("Found username using CSS_SELECTOR")

driver.quit()
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/tables")
time.sleep(2)

cell = driver.find_element(By.XPATH, "//table[@id='table1']//tr[3]/td[2]")
print("Cell text:", cell.text)

driver.quit()
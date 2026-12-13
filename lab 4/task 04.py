
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
alert.accept()

accept_result = driver.find_element(By.ID, "confirmResult").text
print("After Accept:", accept_result)

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
alert.dismiss()

dismiss_result = driver.find_element(By.ID, "confirmResult").text
print("After Dismiss:", dismiss_result)

driver.quit()

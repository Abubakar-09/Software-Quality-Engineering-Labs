
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "alertButton").click()
alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert
print("Confirmation Dialog:", alert.text)
alert.accept()

driver.find_element(By.ID, "promtButton").click()
alert = driver.switch_to.alert
print("Prompt Dialog:", alert.text)
alert.dismiss()

driver.quit()

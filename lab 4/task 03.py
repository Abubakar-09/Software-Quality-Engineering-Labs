
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://demoqa.com/alerts")

name = "Abubakar"

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert

print("Prompt Message:", alert.text)
alert.send_keys(name)
alert.accept()

response = driver.find_element(By.ID, "promptResult").text
print("Prompt Response:", response)

assert name in response, "Name was not found in the response!"

print("Verification Passed!")

driver.quit()

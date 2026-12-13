from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://demoqa.com/radio-button")

yes_label = driver.find_element(By.XPATH, "//label[@for='yesRadio']")
impressive_label = driver.find_element(By.XPATH, "//label[@for='impressiveRadio']")
yes_input = driver.find_element(By.ID, "yesRadio")
impressive_input = driver.find_element(By.ID, "impressiveRadio")
yes_label.click()
assert yes_input.is_selected(), "'Yes' radio option is not selected."
assert not impressive_input.is_selected(), "'Impressive' should not be selected."
print("Verified: Only 'Yes' is selected.")
impressive_label.click()
assert impressive_input.is_selected(), "'Impressive' radio option is not selected."
assert not yes_input.is_selected(), "'Yes' should be automatically deselected when 'Impressive' is chosen."
print("Exercise 5 Verification Passed (Firefox): Mutual exclusivity verified successfully.")
driver.quit()
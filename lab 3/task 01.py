from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)
first_name_input = driver.find_element(By.ID, "firstName")
last_name_input = driver.find_element(By.ID, "lastName")
email_input = driver.find_element(By.ID, "userEmail")
gender_radio = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
mobile_input = driver.find_element(By.ID, "userNumber")
first_name_input.send_keys("John")
last_name_input.send_keys("Doe")
email_input.send_keys("john.doe@example.com")
driver.execute_script("arguments[0].click();", gender_radio)
mobile_input.send_keys("9876543210")
assert first_name_input.get_attribute("value") == "John", "First name verification failed!"
assert last_name_input.get_attribute("value") == "Doe", "Last name verification failed!"
assert email_input.get_attribute("value") == "john.doe@example.com", "Email verification failed!"
assert mobile_input.get_attribute("value") == "9876543210", "Mobile verification failed!"
print("Exercise 3 Verification Passed (Firefox): All fields populated and verified successfully.")
driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://demoqa.com/checkbox")
expand_btn = driver.find_element(By.CLASS_NAME, "rct-collapse-btn")
expand_btn.click()    
checkbox = driver.find_element(By.XPATH, "//span[@class='rct-checkbox']")
checkbox_input = driver.find_element(By.XPATH, "//input[@id='tree-node-home']")
initial_state = checkbox_input.is_selected()
print(f"Initial Checkbox State: {initial_state}")
checkbox.click()
new_state = checkbox_input.is_selected()
assert new_state != initial_state, "Checkbox state did not change after first click!"
print(f"State after first click: {new_state}")
checkbox.click()
final_state = checkbox_input.is_selected()
assert final_state == initial_state, "Checkbox did not return to its original state!"
print(f"Exercise 4 Verification Passed (Firefox): Checkbox successfully returned to initial state ({final_state}).")
driver.quit()
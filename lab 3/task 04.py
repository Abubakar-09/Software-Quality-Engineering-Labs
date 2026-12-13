from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/dropdown")
dropdown_element = driver.find_element(By.ID, "dropdown")
select = Select(dropdown_element)

select.select_by_visible_text("Option 1")
selected_option = select.first_selected_option
print(f"Selected by Visible Text: {selected_option.text}")
assert selected_option.text == "Option 1"
select.select_by_value("2")
selected_option = select.first_selected_option
print(f"Selected by Value ('2'): {selected_option.text}")
assert selected_option.text == "Option 2"
select.select_by_index(1)
selected_option = select.first_selected_option
print(f"Selected by Index (1): {selected_option.text}")
assert selected_option.text == "Option 1"
print("Exercise 6 Verification Passed (Firefox): All dropdown selection methods executed and verified.")
driver.quit()
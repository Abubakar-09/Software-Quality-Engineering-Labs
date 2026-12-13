from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.wikipedia.org")
print("First Website Title:", driver.title)
print("First Website URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.github.com")
print("Second Website Title:", driver.title)
print("Second Website URL:", driver.current_url)
time.sleep(2)

driver.back()
print("Title after back():", driver.title)
time.sleep(2)

driver.forward()
print("Title after forward():", driver.title)
time.sleep(2)

driver.refresh()
print("Title after refresh():", driver.title)
time.sleep(2)

driver.quit()
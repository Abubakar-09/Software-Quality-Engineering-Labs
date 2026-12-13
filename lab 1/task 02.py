from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://example.com")
time.sleep(2)

driver.get("https://www.iana.org")
time.sleep(2)

driver.get("https://www.w3.org")
time.sleep(2)

driver.back()
driver.back()
print("Current title after two back() calls:", driver.title)
time.sleep(2)

driver.forward()
print("Current title after one forward() call:", driver.title)
time.sleep(2)

driver.quit()
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")
print("Site 1 Title:", driver.title)
print("Site 1 URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.python.org")
print("Site 2 Title:", driver.title)
print("Site 2 URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.github.com")
print("Site 3 Title:", driver.title)
print("Site 3 URL:", driver.current_url)
time.sleep(2)

driver.back()
driver.back()
print("Title after going back twice:", driver.title)
time.sleep(2)

driver.forward()
print("Title after going forward once:", driver.title)
time.sleep(2)

driver.quit()
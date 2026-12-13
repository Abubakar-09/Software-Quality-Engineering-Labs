from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.python.org")
title_before = driver.title
time.sleep(2)

driver.refresh()
time.sleep(2)

title_after = driver.title

if title_before == title_after:
    print("Title remained the same before and after refresh:", title_after)
else:
    print("Title changed. Before:", title_before, "| After:", title_after)

driver.quit()
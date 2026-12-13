from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

os.makedirs("screenshots", exist_ok=True)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

sites = {
    "example": "https://example.com",
    "python": "https://www.python.org",
    "wikipedia": "https://www.wikipedia.org"
}

for name, url in sites.items():
    driver.get(url)
    time.sleep(2)
    path = os.path.join("screenshots", f"{name}.png")
    driver.save_screenshot(path)
    print(f"Saved: {path}")

driver.quit()
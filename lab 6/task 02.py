from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os

os.makedirs("screenshots", exist_ok=True)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://www.python.org")

wait = WebDriverWait(driver, 10)
header = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "header")))

out_path = os.path.join("screenshots", "header_section.png")
header.screenshot(out_path)
print(f"Saved header screenshot: {out_path}")

driver.quit()
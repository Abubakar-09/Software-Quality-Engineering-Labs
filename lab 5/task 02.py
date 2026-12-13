import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"


def measure_implicit_wait(timeout_sec: int = 10) -> float:
    driver = webdriver.Firefox()
    driver.implicitly_wait(timeout_sec)
    try:
        driver.get(URL)
        start = time.perf_counter()
        btn = driver.find_element(By.ID, "enableAfter")
        elapsed = time.perf_counter() - start
        print(f"[Firefox] Implicit wait find_element took: {elapsed:.2f}s (enabled={btn.is_enabled()})")
        return elapsed
    finally:
        driver.quit()


def measure_explicit_wait(timeout_sec: int = 10) -> float:
    driver = webdriver.Firefox()
    try:
        driver.get(URL)
        start = time.perf_counter()
        btn = WebDriverWait(driver, timeout_sec).until(
            EC.element_to_be_clickable((By.ID, "enableAfter"))
        )
        elapsed = time.perf_counter() - start
        print(f"[Firefox] Explicit wait (clickable) took: {elapsed:.2f}s (enabled={btn.is_enabled()})")
        return elapsed
    finally:
        driver.quit()


if __name__ == "__main__":
    measure_implicit_wait(10)
    measure_explicit_wait(10)
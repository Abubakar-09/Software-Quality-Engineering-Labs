import unittest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


class LoginOrSearchTest(unittest.TestCase):

    def setUp(self):
        self.screenshot_dir = "failure_screenshots"
        os.makedirs(self.screenshot_dir, exist_ok=True)
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()

    def tearDown(self):
        if hasattr(self._outcome, "errors"):
            result = self._outcome.errors
            for test, exc_info in result:
                if exc_info:
                    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"FAIL_{self._testMethodName}_{ts}.png"
                    filepath = os.path.join(self.screenshot_dir, filename)
                    self.driver.save_screenshot(filepath)
                    print(f"\nFailure screenshot saved: {filepath}")
        self.driver.quit()

    def test_wrong_title_assertion(self):
        self.driver.get("https://example.com")
        self.assertEqual(self.driver.title, "Expected Wrong Title")


if __name__ == "__main__":
    unittest.main()
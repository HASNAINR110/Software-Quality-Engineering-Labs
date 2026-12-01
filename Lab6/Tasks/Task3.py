
import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            self.assertIn("Google", self.driver.title)
            print("Test Passed!")

        except AssertionError:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            filename = "failure_" + timestamp + ".png"

            self.driver.save_screenshot(filename)
            print("Failure screenshot saved:", filename)
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()

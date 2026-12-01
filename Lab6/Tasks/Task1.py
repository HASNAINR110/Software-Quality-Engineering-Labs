
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")
    driver.maximize_window()
    time.sleep(2)
    driver.save_screenshot("google.png")
    print("Google screenshot saved!")

    driver.get("https://www.wikipedia.org")
    time.sleep(2)
    driver.save_screenshot("wikipedia.png")
    print("Wikipedia screenshot saved!")

    driver.get("https://www.youtube.com")
    time.sleep(3)
    driver.save_screenshot("youtube.png")
    print("YouTube screenshot saved!")

finally:
    driver.quit()

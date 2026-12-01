
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.selenium.dev/")
    driver.maximize_window()
    time.sleep(3)

    header = driver.find_element(By.TAG_NAME, "nav")

    header.screenshot("header.png")

    print("Header screenshot saved!")

finally:
    driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    start_time = time.time()
    element = driver.find_element(By.ID, "visibleAfter")
    end_time = time.time()

    print("Element located successfully!")
    print("Button text:", element.text)
    print("Implicit Wait Time:",
          round(end_time - start_time, 2), "seconds")

finally:
    driver.quit()

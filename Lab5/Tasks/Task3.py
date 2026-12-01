
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    print("Program Started!")
    driver.get("https://demoqa.com/dynamic-properties")
    print("Website Opened Successfully!")

    start_time = time.time()
    wait = WebDriverWait(driver, 15)

    element = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "visibleAfter")
        )
    )

    end_time = time.time()

    print("Element Located Successfully!")
    print("Button Text:", element.text)
    print("Explicit Wait Time:",
          round(end_time - start_time, 2), "seconds")

except Exception as e:
    print("Error:", e)

finally:
    driver.quit()
    print("Browser Closed!")

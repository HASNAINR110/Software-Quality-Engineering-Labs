from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    button1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button1.click()
    print("Enable After button clicked successfully!")

    button2 = wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    print("Color Change button is clickable!")
    print("Button text:", button2.text)

    button3 = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    button3.click()
    print("Visible After button clicked successfully!")

finally:
    driver.quit()
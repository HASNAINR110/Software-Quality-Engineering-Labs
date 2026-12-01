
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert

print("Alert Message:", alert.text)

alert.dismiss()

time.sleep(2)

result = driver.find_element(By.ID, "confirmResult")

print("Confirmation Result:", result.text)

driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "alertButton").click()

alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()

time.sleep(2)

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.accept()

time.sleep(2)

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
print("Prompt Alert:", alert.text)
alert.send_keys("Hasnain Raza")
alert.accept()

time.sleep(2)

driver.quit()

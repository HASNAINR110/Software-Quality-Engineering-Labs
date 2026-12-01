
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert

print("First Alert Message:", alert.text)
alert.accept()
time.sleep(2)

result1 = driver.find_element(By.ID, "confirmResult")
print("After Accept:", result1.text)

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert

print("Second Alert Message:", alert.text)
alert.dismiss()
time.sleep(2)

result2 = driver.find_element(By.ID, "confirmResult")
print("After Dismiss:", result2.text)

driver.quit()

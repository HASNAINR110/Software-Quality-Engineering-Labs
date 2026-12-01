
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

name = "Hasnain Raza"

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert

print("Prompt Message:", alert.text)

alert.send_keys(name)

alert.accept()

time.sleep(2)

result = driver.find_element(By.ID, "promptResult")

print("Prompt Result:", result.text)

if name in result.text:
    print("Verification Successful")
else:
    print("Verification Failed")

driver.quit()

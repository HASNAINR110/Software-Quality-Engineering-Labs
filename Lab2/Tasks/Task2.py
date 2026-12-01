
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://practicetestautomation.com/practice-test-login/")

username1 = driver.find_element(By.ID, "username")
print("Username field found by ID")

username2 = driver.find_element(By.NAME, "username")
print("Username field found by NAME")

username3 = driver.find_element(By.CSS_SELECTOR, "#username")
print("Username field found by CSS Selector")

driver.quit()


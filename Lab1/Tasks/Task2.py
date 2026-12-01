
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.get("https://www.python.org")
time.sleep(2)

driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("After Back Twice:")
print("Current Page Title:", driver.title)

driver.forward()
time.sleep(2)

print("After Forward Once:")
print("Current Page Title:", driver.title)

driver.quit()

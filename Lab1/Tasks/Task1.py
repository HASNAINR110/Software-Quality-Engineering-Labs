
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Website 1")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("\nWebsite 2")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.python.org")
print("\nWebsite 3")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.back()
driver.back()

print("\nAfter Back Twice:")
print("Current Page Title:", driver.title)
time.sleep(2)

driver.forward()

print("\nAfter Forward Once:")
print("Current Page Title:", driver.title)
time.sleep(2)

driver.quit()

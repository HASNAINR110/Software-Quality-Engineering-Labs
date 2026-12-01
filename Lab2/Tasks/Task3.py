from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_forms.asp")

text_inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)

print("Total text inputs:", len(text_inputs))

for element in text_inputs:
    print("Input ID:", element.get_attribute("id"))

driver.quit()
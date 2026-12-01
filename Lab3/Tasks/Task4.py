
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

html = """data:text/html,
<select id="city">
    <option value="sel">-- Select city --</option>
    <option value="khp">Khairpur</option>
    <option value="khi">Karachi</option>
    <option value="isb">Islamabad</option>
</select>"""

driver = webdriver.Chrome()
driver.get(html)

dropdown = driver.find_element(By.ID, "city")
select = Select(dropdown)

select.select_by_visible_text("-- Select city --")
print("By visible text:", select.first_selected_option.text)

select.select_by_index(1)
print("By index       :", select.first_selected_option.text)

select.select_by_value("khi")
print("By value       :", select.first_selected_option.text)

select.select_by_value("isb")
print("By value       :", select.first_selected_option.text)

time.sleep(5)
driver.quit()


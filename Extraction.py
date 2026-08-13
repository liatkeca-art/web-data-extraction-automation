import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from pynput.keyboard import Key, Controller
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

# Files location


driver = webdriver.Chrome()

driver.get("https://")

driver.find_element(By.ID,"area3").click()

time.sleep(2)

Report = Select(driver.find_element(By.CSS_SELECTOR,"#ReportingPeriod"))
Report.select_by_visible_text('Year over Year')

time.sleep(2)

Start = Select(driver.find_element(By.CSS_SELECTOR,"#YOYStartYear"))
Start.select_by_visible_text('2025')

time.sleep(2)

End = Select(driver.find_element(By.CSS_SELECTOR,"#YOYEndYear"))
End.select_by_visible_text('2026')

select_element = driver.find_element(By.ID, "ddlUser")  # Change ID if necessary
options = select_element.find_elements(By.TAG_NAME, "option")

# Extract and print option names
VTN = [option.text.strip() for option in options]
print(VTN)

values = [option.get_attribute("value") for option in options]
print(values)

for v in values[1:]:
    time.sleep(2)
    Community = Select(driver.find_element(By.CSS_SELECTOR,"#ddlUser"))
    time.sleep(1)
    print(v)
    Community.select_by_value(v)

    driver.find_element(By.ID,"ctl00_contentForm_btnViewStats").click()
    time.sleep(2)
    



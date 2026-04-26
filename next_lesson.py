from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import math



link = "https://suninjuly.github.io/selects1.html"
try:
    browser = webdriver.Chrome()
    browser.get(link)
    a = browser.find_element(By.CSS_SELECTOR,"#num1").text
    b = browser.find_element(By.CSS_SELECTOR,"#num2").text
    c = int(a) + int(b)

    select = Select(browser.find_element(By.TAG_NAME,"select"))
    select.select_by_value(str(c))




    button = browser.find_element(By.CSS_SELECTOR,"button[type='submit']")
    button.click()


finally:
    time.sleep(5)
    browser.quit()




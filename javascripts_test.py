from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

link = "https://suninjuly.github.io/execute_script.html"
try:
    browser = webdriver.Chrome()
    browser.get(link)
    x_text = browser.find_element(By.CSS_SELECTOR,"span[id='input_value']").text
    y = calc(int(x_text))

    browser.execute_script("window.scrollBy(0,100);")

    input = browser.find_element(By.CSS_SELECTOR,"input[id='answer']")
    input.send_keys(str(y))

    checkbox = browser.find_element(By.CSS_SELECTOR,"[for='robotCheckbox']")
    checkbox.click()


    robotsRule = browser.find_element(By.CSS_SELECTOR,"[for='robotsRule']")
    robotsRule.click()


    button = browser.find_element(By.CSS_SELECTOR,"button[type='submit']")
    button.click()


finally:
    time.sleep(10)
    browser.quit()




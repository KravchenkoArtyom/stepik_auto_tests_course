from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element
from selenium.webdriver.support.wait import WebDriverWait
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))


link = "https://suninjuly.github.io/explicit_wait2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    price_locator = (By.CSS_SELECTOR, '#price')
    WebDriverWait(browser, 13).until(
        EC.text_to_be_present_in_element(price_locator, "100")
    )

    book_button = browser.find_element(By.CSS_SELECTOR,'button[id="book"]')
    book_button.click()

    x_text = browser.find_element(By.CSS_SELECTOR,'span[id = "input_value"]').text
    y = calc(x_text)

    input_text = browser.find_element(By.CSS_SELECTOR,'input[id="answer"]')
    input_text.send_keys(y)

    solve = browser.find_element(By.CSS_SELECTOR,'button[id="solve"]').click()

finally:
    time.sleep(360)
    browser.quit()

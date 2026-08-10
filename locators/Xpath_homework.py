import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By, ByType


def pause(seconds):
    time.sleep(seconds)

driver = webdriver.Chrome()

page_url = "https://demoqa.com/"

try:
    driver.get(page_url)
    elements_btn = driver.find_element(By.XPATH,
                                       '//a[@href="/elements"]')
    pause(2)
    elements_btn.click()
    pause(3)
    buttons_btn = driver.find_element(By.XPATH,
                                      '//div[@class="element-list accordion-collapse collapse show"]/ul/li[5]/a[@class="router-link"]')
    buttons_btn.click()
    pause(3)
    click_me_btn = driver.find_element(By.XPATH, '//div[@class="mt-4"][2]/button[@class="btn btn-primary"]')
    click_me_btn.click()
    pause(4)
    message_element = driver.find_element(By.XPATH, '//p[@id="dynamicClickMessage"]')
    text_of_mess_elem = message_element.text
    print(text_of_mess_elem)
    right_click_btn = driver.find_element(By.XPATH, '//div[@class="mt-4"][1]/button[@class="btn btn-primary"]')
    ActionChains(driver).context_click(right_click_btn).perform()
    pause(3)
    text_of_right_click_element = driver.find_element(By.XPATH, '//p[@id="rightClickMessage"]')
    text_of_rce = text_of_right_click_element.text
    print(text_of_rce)
    pause(2)
    double_click_btn = driver.find_element(By.XPATH,
                                           '//div/button[@type="button" and @class="btn btn-primary" and text()="Double Click Me"]')
    ActionChains(driver).double_click(double_click_btn).perform()
    pause(2)
    text_of_doubl_clk_btn = driver.find_element(By.XPATH, '//p[@id="doubleClickMessage"]')
    text_of_dbl_clk_btn = text_of_doubl_clk_btn.text
    print(text_of_dbl_clk_btn)


finally:
    driver.quit()

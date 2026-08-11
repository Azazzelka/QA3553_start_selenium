import time
from sys import maxsize

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


def pause(seconds):
    time.sleep(seconds)

def scroll_actions(driver):
    actions = ActionChains(driver)
    for _ in range(5):
        actions.scroll_by_amount(0, 50).perform()  # прокрутка вниз на 700px
        time.sleep(0.5)


driver = webdriver.Chrome()
driver.maximize_window()

page_url = "https://demoqa.com/"

try:
    driver.get(page_url)
    pause(1)
    alerts_frames_window_btn = driver.find_element(By.XPATH, '//a[@href="/alertsWindows"]')
    alerts_frames_window_btn.click()
    pause(2)
    forms_btn = driver.find_element(By.XPATH, '//*[text()="Forms"]/parent::div')
    forms_btn.click()
    pause(2)
    practice_form_btn = driver.find_element(By.XPATH, '//a[@href="/automation-practice-form"]')
    practice_form_btn.click()
    pause(2)
    input_name = driver.find_element(By.XPATH, '//input[@placeholder="First Name" and @id="firstName"]')
    input_name.send_keys('Vladimir')
    pause(1)
    input_last_name = driver.find_element(By.XPATH, '//input[@placeholder="Last Name" and @id="lastName"]')
    input_last_name.send_keys('Zavodianny')
    pause(2)
    input_email = driver.find_element(By.XPATH, '//*[@id="userEmail"]')
    input_email.send_keys('zavodyanny@icloud.com')
    pause(2)
    gender_radio_btn_male = driver.find_element(By.XPATH, '//*[@id="gender-radio-1"]')
    gender_radio_btn_male.click()
    pause(2)
    input_mobile = driver.find_element(By.XPATH, '//*[@id="userNumber"]')
    input_mobile.send_keys('0534825047')
    pause(2)
    date_of_birth = driver.find_element(By.XPATH, '//*[@id="dateOfBirthInput"]')
    date_of_birth.click()
    pause(1)
    mnth = driver.find_element(By.XPATH, '//select[@class="react-datepicker__month-select"]')
    mnth.click()
    pause(1)
    Select(mnth).select_by_visible_text("September")
    pause(1)
    year = driver.find_element(By.XPATH, '//select[@class="react-datepicker__year-select"]')
    Select(year).select_by_value('1997')
    pause(2)
    day_20 = driver.find_element(By.XPATH, '//div[contains(@class, "react-datepicker__day--020")]')
    day_20.click()
    pause(3)
    subjects_btn = driver.find_element(By.XPATH, '//input[@id="subjectsInput"]')
    subjects_btn.send_keys('m')
    pause(2)
    choose_math = driver.find_element(By.XPATH, '//div[@id="react-select-2-option-0"]')
    choose_math.click()
    pause(3)
    hobbies_reading = driver.find_element(By.XPATH, '//input[@id="hobbies-checkbox-2"]')
    hobbies_reading.click()
    pause(1)
    current_address = driver.find_element(By.XPATH, '//textarea[@placeholder="Current Address"]')
    current_address.send_keys('Tel Aviv Jaffo, Hagibour Ha-almoni 60')
    pause(2)
    scroll_actions(driver)
    pause(1)

    submit_btn = driver.find_element(By.XPATH, '//button[@id="submit"]')
    submit_btn.click()
    pause(2)

    form_elem = driver.find_element(By.XPATH, '//div[@class="table-responsive"]/table/tbody')
    rows = form_elem.find_elements(By.TAG_NAME, 'tr')
    form_dict = {}
    for row in rows:
        r = row.find_elements(By.TAG_NAME, 'td')
        key = r[0].text
        value = r[1].text
        form_dict[key] = value

    for k, v in form_dict.items():
        print(f'{k}:{v}')
finally:
    driver.quit()


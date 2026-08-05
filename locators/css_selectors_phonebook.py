from selenium import webdriver
from selenium.webdriver.common.by import By

page_url = "https://telranedu.web.app/login"


driver = webdriver.Chrome()
try:
    driver.get(page_url)
    button_log = driver.find_element(By.CSS_SELECTOR, 'button[name="login"]')
    print(button_log.tag_name)
    print(button_log.text)

    button_reg = driver.find_element(By.CSS_SELECTOR, 'button[name="registration"]')
    print(button_reg.tag_name)
    print(button_reg.text)

    input_email = driver.find_element(By.CSS_SELECTOR, 'input[name="email"]')
    print(input_email.tag_name)
    print(input_email.text)
    print(input_email.get_attribute("placeholder"))

    input_password = driver.find_element(By.CSS_SELECTOR, 'input[name="password"]')
    print(input_password.tag_name)
    print(input_password.text)
    print(input_password.get_attribute("placeholder"))

    home_button = driver.find_element(By.CSS_SELECTOR, 'a[href="/home"]')
    print(home_button.tag_name)
    print(home_button.text)
    print(home_button.get_attribute('href'))

    about_button = driver.find_element(By.CSS_SELECTOR, 'a[href="/about"]')
    print(about_button.tag_name)
    print(about_button.text)
    print(about_button.get_attribute('href'))

    login_page = driver.find_element(By.CSS_SELECTOR, 'a.active[href="/login"')
    print(login_page.tag_name)
    print(login_page.text)
    print(login_page.get_attribute('class'))
    print(login_page.get_attribute('href'))
    print(login_page.get_attribute('style'))
    print(login_page.get_attribute('aria-current'))

    header = driver.find_element(By.CSS_SELECTOR, 'div.navbar-component_nav__1X_4m')
    header_list = header.text.splitlines()
    print(header_list)

    container = driver.find_element(By.CSS_SELECTOR, 'div[id="root"]')
    print(container.tag_name)
    print(container.get_attribute('class'))
finally:
    driver.quit()
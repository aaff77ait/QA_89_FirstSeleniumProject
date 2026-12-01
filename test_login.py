from selenium import webdriver
from selenium.webdriver.common.by import By

URL = 'https://telranedu.pages.dev/login'


# Pytest sees only the files that starts with 'test_...'

def test_login_page():
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        # <input name="email" placeholder="Email" value="" oldautocomplete="remove" autocomplete="off">
        element = driver.find_element(By.NAME, 'email')

        # is_displayed - проверяет, есть ли этот элемент на странице (TRUE / FALSE)
        assert element.is_displayed()

        # input("Press [Enter] to close browser ") - с этим возникает ошибка при запуске!
    finally:
        driver.quit()


def test_login_button_is_displayed():
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        button_login = driver.find_element(By.XPATH, "//button[text()='Login']")
        assert button_login.is_displayed()
    finally:
        driver.quit()


def test_registration_button_is_displayed():
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        button_registration = driver.find_element(By.XPATH, "//button[text()='Registration']")
        assert button_registration.is_displayed()
    finally:
        driver.quit()


def test_login_button_is_enabled():
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        button_login = driver.find_element(By.XPATH, "//button[text()='Login']")
        # is_enabled -- проверяет, что с элементом можно взаимодействовать (кликабельный)
        assert button_login.is_enabled()
    finally:
        driver.quit()

# ФИКСТУРА - данные, окружение в ПайТест
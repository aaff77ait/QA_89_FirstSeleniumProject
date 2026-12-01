import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

URL = 'https://telranedu.pages.dev/login'

# Декоратор говорит, что эта функция - не тест,
# а заготовка, чтобы передавать её в другие тесты
@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.get(URL)

    # передает все то, что до этого, в другие функции
    yield driver
    driver.quit()

# переделаем наши функции из "test_login.py"
def test_login_page(driver_browser):
        element = driver_browser.find_element(By.NAME, 'email')
        assert element.is_displayed()
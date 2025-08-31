import allure
import pytest
from selenium import webdriver
from helpers.urls import Urls


@pytest.fixture() # Создание драйвера
def driver():
    browser = webdriver.Firefox()
    yield browser
    browser.quit()

@pytest.fixture # Открытие главной страницы
@allure.step('Открываем главную страницу')
def open_main_page(driver):
    driver.get(Urls.url_main_page)

@pytest.fixture # Открытие страницы "Для кого самокат"
@allure.step('Открываем страницу "Для кого самокат"')
def open_order_page(driver):
    driver.get(Urls.url_order_page)
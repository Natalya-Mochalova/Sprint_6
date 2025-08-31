import allure
import pytest
from pages.main_page import MainPage
from helpers.urls import Urls    


class TestLogoOnPage:
    @allure.title('Переходим на главную страницу через лого "Самокат"')
    def test_scooter_logo_redirect(self, driver, open_order_page):
        main_page = MainPage(driver)
        main_page.click_to_logo_scooter()
        assert main_page.get_current_url() == Urls.url_main_page


    @allure.title('Переходим на дзен через лого Яндекс')
    def test_yandex_logo_redirect(self, driver, open_order_page):
        main_page = MainPage(driver)
        main_page.click_to_logo_yandex()
        main_page.switch_window()
        assert main_page.check_dzen_button
    
import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.locators_main_page import LocatorsMainPage as Main
from locators.locators_order_page import LocatorsOrderPage as Order
from helpers.data import UserData


class TestOrder:
    @allure.title('Позитивный сценарий заказа самоката')
    @allure.description('Проверка перехода на страницу заказа самоката через две кнопоки "Заказать" на главной странице;' 
                         'заполнение формы для заказа; уведомление об успешном заказе')
    @pytest.mark.parametrize(
        'button_order, name, lastname, address, phone, station, date, period, color, comment',
        [
             (Main.button_top_order, UserData.name_user_1, UserData.lastname_user_1, UserData.address_user_1, UserData.phone_user_1, UserData.station_user_1, 
              UserData.date_user_1, Order.rent_period_three_days, Order.check_black_scooter, UserData.comment_user_1),
             (Main.button_bottom_order, UserData.name_user_2, UserData.lastname_user_2, UserData.address_user_2, UserData.phone_user_2, UserData.station_user_2, 
              UserData.date_user_2, Order.rent_period_five_days, Order.check_gray_scooter, UserData.comment_user_2)
        ]
    )
    def test_order_is_success(self, driver, open_main_page, button_order, name, lastname, address, phone, station, date, period, color, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.click_cookie_accept()
        main_page.scroll_to_locator(button_order)
        main_page.wait_visibility_of_element(button_order)
        main_page.find_element(button_order) 
        main_page.click_button_order(button_order)
        message = order_page.open_window_order_success(name, lastname, address, phone, station, date, period, color, comment)
        assert message == 'Посмотреть статус'
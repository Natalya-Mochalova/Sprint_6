import allure
from locators.locators_order_page import LocatorsOrderPage
from pages.base_page import BasePage


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LocatorsOrderPage()
    
    @allure.step('Клик на кнопку "Далее"')
    def click_button_next(self, locator):
        self.wait_clicable_and_click(locator)

    @allure.step('Клик на кнопку "Заказать"')
    def click_button_order_rent(self, locator):
        self.wait_clicable_and_click(locator)

    @allure.step('Клик на кнопку "Да')
    def click_button_yes(self, locator):
        self.wait_clicable_and_click(locator)  

    @allure.step('Заполнить данные на странице "Для кого самокат"')
    def fill_user_data(self, name, lastname, address, phone, station):
        self.wait_visibility_of_element(self.locators.input_name)
        self.send_keys_to_input(self.locators.input_name, name)
        self.send_keys_to_input(self.locators.input_lastname, lastname)
        self.send_keys_to_input(self.locators.input_address, address)
        self.send_keys_to_input(self.locators.input_station, station)
        self.wait_clicable_and_click(self.locators.button_station)
        self.send_keys_to_input(self.locators.input_phone, phone)

    @allure.step('Заполнить данные на странице "Про аренду"')
    def fill_in_about_rent(self, date, renta, color, comment: str):
        self.send_keys_to_input(self.locators.input_date, date)
        self.wait_clicable_and_click(self.locators.emty_place)
        self.wait_visibility_and_click(self.locators.dropdown_rental_period)
        self.wait_clicable_and_click(renta)
        self.wait_clicable_and_click(color)
        self.send_keys_to_input(self.locators.input_comment, comment)       

    @allure.step('Появление окна об успешном заказе')
    def open_window_order_success(self, name, lastname, address, phone, station, data, renta, color, comment):
        self.fill_user_data(name, lastname, address, phone, station)
        self.click_button_next(self.locators.button_next)
        self.fill_in_about_rent(data, renta, color, comment)
        self.click_button_order_rent(self.locators.button_order)
        self.click_button_yes(self.locators.button_yes)
        success_mes = self.get_text_locator(self.locators.button_view_status)
        return success_mes        
    
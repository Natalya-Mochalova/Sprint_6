import allure
from locators.locators_logo_on_page import LocatorsLogoOnPage
from locators.locators_main_page import LocatorsMainPage
from pages.base_page import BasePage


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LocatorsMainPage()

    @allure.step('Принять куки')
    def click_cookie_accept(self):
        self.wait_visibility_and_click(LocatorsMainPage.button_accept_cookies)

    @allure.step('Скролл к списку вопросов')
    def scroll_to_faq(self):
        self.scroll_to_locator(LocatorsMainPage.faq_section)
        self.wait_visibility_of_element(LocatorsMainPage.faq_section)
    
    @allure.step('Клик на Вопрос')
    def click_button_question(self, locator):
        self.wait_visibility_and_click(locator)

    @allure.step('Проверка текста в ответе')
    def check_text_drop_down_list(self, locator, text_locator):
        self.scroll_to_faq()
        self.scroll_to_locator(locator)
        self.click_button_question(locator)
        self.wait_visibility_of_element(text_locator)
        answer = self.get_text_locator(text_locator)
        return answer
    
    @allure.step('Клик на кнопку Заказать')
    def click_button_order(self, locator):
        self.wait_visibility_and_click(locator)

    @allure.step("Клик по логотипу Яндекса")
    def click_to_logo_yandex(self):
        self.wait_visibility_and_click(LocatorsLogoOnPage.logo_yandex)

    @allure.step("Клик по лого самоката")
    def click_to_logo_scooter(self):
        self.wait_visibility_and_click(LocatorsLogoOnPage.logo_scooter)

    @allure.step('Найти логотип на странице Дзена')
    def check_dzen_button(self):
        return self.wait_visibility_of_element(LocatorsLogoOnPage.logo_dzen)
    

import allure
import pytest
from pages.main_page import MainPage
from locators.locators_main_page import LocatorsMainPage
from helpers.data import TestData


class TestFAQList:
    @allure.title('Проверка выпадающего списка вопросы-ответы')
    @pytest.mark.parametrize(
        'locator, answer_current, answer_exc',
        [
            (LocatorsMainPage.button_question_1, LocatorsMainPage.text_answer_1, TestData.text_1),
            (LocatorsMainPage.button_question_2, LocatorsMainPage.text_answer_2, TestData.text_2),
            (LocatorsMainPage.button_question_3, LocatorsMainPage.text_answer_3, TestData.text_3),
            (LocatorsMainPage.button_question_4, LocatorsMainPage.text_answer_4, TestData.text_4),
            (LocatorsMainPage.button_question_5, LocatorsMainPage.text_answer_5, TestData.text_5),
            (LocatorsMainPage.button_question_6, LocatorsMainPage.text_answer_6, TestData.text_6),
            (LocatorsMainPage.button_question_7, LocatorsMainPage.text_answer_7, TestData.text_7),
        ]
    )
    
    def test_faq_list(self, driver, open_main_page, locator, answer_current, answer_exc):
        main_page = MainPage(driver)
        main_page.click_cookie_accept()
        answer = main_page.check_text_drop_down_list(locator, answer_current)
        assert answer == answer_exc
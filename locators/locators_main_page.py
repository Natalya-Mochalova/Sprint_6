from selenium.webdriver.common.by import By

class LocatorsMainPage:
    text_answer_1 = [By.ID, 'accordion__panel-0']  # текст ответа вопрос 1
    text_answer_2 = [By.ID, 'accordion__panel-1']  # текст ответа вопрос 2
    text_answer_3 = [By.ID, 'accordion__panel-2']  # текст ответа вопрос 3
    text_answer_4 = [By.ID, 'accordion__panel-3']  # текст ответа вопрос 4
    text_answer_5 = [By.ID, 'accordion__panel-4']  # текст ответа вопрос 5
    text_answer_6 = [By.ID, 'accordion__panel-5']  # текст ответа вопрос 6
    text_answer_7 = [By.ID, 'accordion__panel-6']  # текст ответа вопрос 7
    text_answer_8 = [By.ID, 'accordion__panel-7']  # текст ответа вопрос 8

    button_question_1 = [By.ID, 'accordion__heading-0']  # кнопка выпадающего списка 1
    button_question_2 = [By.ID, 'accordion__heading-1']  # кнопка выпадающего списка 2
    button_question_3 = [By.ID, 'accordion__heading-2']  # кнопка выпадающего списка 3
    button_question_4 = [By.ID, 'accordion__heading-3']  # кнопка выпадающего списка 4
    button_question_5 = [By.ID, 'accordion__heading-4']  # кнопка выпадающего списка 5
    button_question_6 = [By.ID, 'accordion__heading-5']  # кнопка выпадающего списка 6
    button_question_7 = [By.ID, 'accordion__heading-6']  # кнопка выпадающего списка 7
    button_question_8 = [By.ID, 'accordion__heading-7']  # кнопка выпадающего списка 8

    button_top_order = [By.CLASS_NAME, 'Button_Button__ra12g']
    button_bottom_order = [By.XPATH, './/div[@class = "Home_RoadMap__2tal_"]//button[text() = "Заказать"]']
    button_accept_cookies = [By.CLASS_NAME, 'App_CookieButton__3cvqF']

    faq_section = [By.CLASS_NAME, 'Home_FAQ__3uVm4']
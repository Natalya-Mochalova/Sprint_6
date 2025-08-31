from selenium.webdriver.common.by import By


class LocatorsOrderPage:
    input_name = [By.XPATH, ".//input[@placeholder='* Имя']"]
    input_lastname = [By.XPATH, ".//input[@placeholder='* Фамилия']"]
    input_address = [By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']"]
    input_station = [By.XPATH, ".//input[@placeholder='* Станция метро']"]
    input_phone = [By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']"]
    input_date = [By.XPATH, ".//input[@placeholder = '* Когда привезти самокат']"]
    input_comment = [By.XPATH, ".//input[@placeholder = 'Комментарий для курьера']"]
    dropdown_rental_period = [By.XPATH, ".//div[text()='* Срок аренды']"]

    button_next = [By.XPATH, './/button[text() = "Далее"]']
    button_order = [By.XPATH, './/div[@class = "Order_Buttons__1xGrp"]//button[text() = "Заказать"]']
    button_yes = [By.XPATH, './/button[text() = "Да"]'] 
    button_station = [By.CLASS_NAME, 'select-search__select']
    button_view_status = [By.XPATH, ".//button[text() = 'Посмотреть статус']"] 

    rent_period_three_days = [By.XPATH, ".//div[text() = 'трое суток']"]
    rent_period_five_days = [By.XPATH, ".//div[text() = 'пятеро суток']"]
    check_black_scooter = [By.ID, 'black']
    check_gray_scooter = [By.ID, 'grey']

    emty_place = [By.CLASS_NAME, 'App_App__15LM-']
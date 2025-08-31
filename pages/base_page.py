import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
    
    # Ожидание отображения локатора
    def wait_visibility_of_element(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
    
   # Ожидание кликабельности локатора
    def wait_element_to_be_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))

    # Ожидание кликабельности локатора и клик по элементу
    def wait_clicable_and_click(self, locator):
        element = WebDriverWait(self.driver,10).until(EC.element_to_be_clickable(locator))
        element.click()

    # Ожидание отображения локатора и клик по элементу
    def wait_visibility_and_click(self, locator):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(locator))
        element.click()

    # Получить текст элемента
    def get_text_locator(self, locator):
        return self.wait_visibility_of_element(locator).text

    # Скролл к нужному элементу
    @allure.title('Скролл к элементу')
    def scroll_to_locator(self, locator):
        element = self.wait_visibility_of_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def send_keys_to_input(self, locator, keys):
        self.driver.find_element(*locator).send_keys(keys)

    # Найти элемент
    def find_element(self, locator):
        self.driver.find_element(*locator)
    
    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.title('Перейти на последнюю открывшуюся вкладку')
    def switch_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
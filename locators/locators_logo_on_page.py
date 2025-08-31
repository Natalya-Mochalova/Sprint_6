from selenium.webdriver.common.by import By


class LocatorsLogoOnPage:
    logo_scooter = [By.CLASS_NAME, 'Header_LogoScooter__3lsAR']
    logo_yandex = [By.CLASS_NAME, 'Header_LogoYandex__3TSOI']
    logo_dzen = [By.XPATH, '//*[contains(@class, "Header_LogoYandex")]']
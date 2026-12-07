from selenium.webdriver.common.by import By

class MainPageLocators:
    order_button_top = [By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']"]
    order_button_bottom = [By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']"]
    cookie_button = [By.XPATH, "//button[text()='да все привыкли']"]
    scooter_logo = [By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]"]
    yandex_logo = [By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]"]
    home_header = [By.XPATH, "//div[contains(@class, 'Home_Header')]"]

    @staticmethod
    def question(index):
        return [By.ID, f'accordion__heading-{index}']

    @staticmethod
    def answer(index):
        return [By.ID, f'accordion__panel-{index}']
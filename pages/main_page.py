from selenium.webdriver.common.by import By

class MainPage():
    order_button_top = [By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']"]
    order_button_bottom = [By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']"]
    cookie_button = [By.XPATH, "//button[text()='да все привыкли']"]

    scooter_logo = [By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]"]
    yandex_logo = [By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]"]

    def __init__(self, driver):
        self.driver = driver

    def click_order_button(self, locator):
        self.driver.find_element(*locator).click()

    def click_cookie_button(self):
        self.driver.find_element(*self.cookie_button).click()

    def click_question(self, index):
        number_question = [By.ID, f'accordion__heading-{index}']
        self.driver.find_element(*number_question).click()

    def get_answer_text(self, index):
        number_question = [By.ID, f'accordion__panel-{index}']
        return self.driver.find_element(*number_question).text

    def is_answer_visible(self, index):
        number_question = [By.ID, f'accordion__panel-{index}']
        return self.driver.find_element(*number_question).is_displayed()

    def click_scooter_logo(self):
        self.driver.find_element(*self.scooter_logo).click()

    def click_yandex_logo(self):
        self.driver.find_element(*self.yandex_logo).click()
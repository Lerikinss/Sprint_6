from selenium.webdriver.common.by import By
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    def click_order_button(self, locator):
        self.click(locator)

    def click_cookie_button(self):
        self.click(MainPageLocators.cookie_button)

    def click_question(self, index):
        number_question = [By.ID, f'accordion__heading-{index}']
        self.click(number_question)

    def get_answer_text(self, index):
        number_question = [By.ID, f'accordion__panel-{index}']
        return self.get_text(number_question)

    def is_answer_visible(self, index):
        number_question = [By.ID, f'accordion__panel-{index}']
        return self.is_visible(number_question)

    def click_scooter_logo(self):
        self.click(MainPageLocators.scooter_logo)

    def click_yandex_logo(self):
        self.click(MainPageLocators.yandex_logo)

    def is_main_page_opened(self):
        return self.is_visible(MainPageLocators.home_header)
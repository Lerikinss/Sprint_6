from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
import allure
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage

class OrderPage(BasePage):

    def set_name(self, name):
        self.fill(OrderPageLocators.name_field, name)

    def set_surname(self, surname):
        self.fill(OrderPageLocators.surname_field, surname)

    def set_address(self, address):
        self.fill(OrderPageLocators.address_field, address)

    def set_phone(self, phone):
        self.fill(OrderPageLocators.phone_number_field, phone)

    def set_metro(self, station):
        self.click(OrderPageLocators.metro_station_field, timeout=15)
        self.fill(OrderPageLocators.metro_station_field, station)
        option = self.find(OrderPageLocators.metro_station_option, timeout=15)
        option.click()

    def click_next_button(self):
        self.click(OrderPageLocators.next_button)

    def set_date(self, date):
        self.fill_and_press(OrderPageLocators.date_field, date, Keys.ESCAPE)

    def set_rent_days(self, days):
        option = [By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{days}']"]
        self.click(OrderPageLocators.rent_days)
        self.click(option)

    def set_black_colour(self):
        self.click(OrderPageLocators.black_colour)

    def set_grey_colour(self):
        self.click(OrderPageLocators.grey_colour)

    def set_comment(self, comment):
        self.fill(OrderPageLocators.comment_field, comment)

    def click_order_button(self):
        self.click(OrderPageLocators.order_button)

    def confirm_order(self):
        self.click(OrderPageLocators.confirm_yes_button)

    def is_order_success_visible(self):
        return self.is_visible(OrderPageLocators.success_title)

    def is_status_button_visible(self):
        return self.is_visible(OrderPageLocators.view_status_button)

    def is_opened(self):
        return self.is_visible(OrderPageLocators.name_field)

    @allure.step('Заполняем данные заказа')
    def make_an_order_info(self, name, surname, address, station, phone):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro(station)
        self.set_phone(phone)

    @allure.step('Заполняем детали аренды')
    def fill_order_details(self, date, days, colour, comment=None):
        self.set_date(date)
        self.set_rent_days(days)
        if colour == 'black':
            self.set_black_colour()
        else:
            self.set_grey_colour()
        if comment is not None:
            self.set_comment(comment)
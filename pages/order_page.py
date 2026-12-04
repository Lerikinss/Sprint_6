from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
import allure

class OrderPage:
    name_field = [By.XPATH, "//input[@placeholder='* Имя']"]
    surname_field = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    address_field = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    metro_station_field = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    metro_station_option = [By.CSS_SELECTOR, '[class*="select-search__option"]']
    phone_number_field = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    next_button = [By.XPATH, "//button[text()='Далее']"]

    date_field = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    rent_days = [By.CLASS_NAME, "Dropdown-placeholder"]
    rent_option = [By.CSS_SELECTOR, "[class*='Dropdown-option']"]
    black_colour = [By.ID, 'black']
    grey_colour = [By.ID, 'grey']
    comment_field = [By.XPATH, "//input[@placeholder='Комментарий для курьера']"]
    order_button = [By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']"]

    confirm_yes_button = [By.XPATH,"//button[text()='Да']"]
    success_title = [By.XPATH, "//div[text()='Заказ оформлен']"]
    view_status_button = [By.XPATH, "//button[text()='Посмотреть статус']"]

    def __init__(self, driver):
        self.driver = driver

    def set_name(self, name):
        self.driver.find_element(*self.name_field).send_keys(name)
    
    def set_surname(self, surname):
        self.driver.find_element(*self.surname_field).send_keys(surname)

    def set_address(self, address):
        self.driver.find_element(*self.address_field).send_keys(address)

    def set_metro(self, station):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(self.metro_station_field))
        self.driver.find_element(*self.metro_station_field).click()
        self.driver.find_element(*self.metro_station_field).send_keys(station)
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.metro_station_option))
        self.driver.find_element(*self.metro_station_option).click()

    def set_phone(self, phone):
        self.driver.find_element(*self.phone_number_field).send_keys(phone)

    def click_next_button(self):
        self.driver.find_element(*self.next_button).click()

    @allure.step('Заполняем данные заказа')
    def make_an_order_info(self, name, surname, address, station, phone):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro(station)
        self.set_phone(phone)

    def set_date(self, date):
        self.driver.find_element(*self.date_field).click()
        self.driver.find_element(*self.date_field).send_keys(date, Keys.ESCAPE)

    def set_rent_days(self, days):
        option = [By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{days}']"]
        self.driver.find_element(*self.rent_days).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(option))
        self.driver.find_element(*option).click()

    def set_black_colour(self):
        self.driver.find_element(*self.black_colour).click()

    def set_grey_colour(self):
        self.driver.find_element(*self.grey_colour).click()

    def set_comment(self, comment):
        self.driver.find_element(*self.comment_field).send_keys(comment)

    def click_order_button(self):
        self.driver.find_element(*self.order_button).click()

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

    def confirm_order(self):
        self.driver.find_element(*self.confirm_yes_button).click()

    def is_order_success_visible(self):
        return self.driver.find_element(*self.success_title).is_displayed()

    def is_status_button_visible(self):
        return self.driver.find_element(*self.view_status_button).is_displayed()

    def is_opened(self):
        return self.driver.find_element(*self.name_field).is_displayed()
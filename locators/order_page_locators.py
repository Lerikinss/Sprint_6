from selenium.webdriver.common.by import By

class OrderPageLocators:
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

    @staticmethod
    def rent_option(days):
        return [By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{days}']"]
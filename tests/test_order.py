import pytest
from pages.order_page import OrderPage
from pages.main_page import MainPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import allure

class TestOrder():
    
    @pytest.mark.parametrize("name, surname, address, station, phone", [
        ("Иван", "Иванов", "Москва, ул. Ленина, 1", "Курская", "88005553535"),
        ("Петр", "Петров", "Москва, Советская, 1", "Партизанская", "89876543322")
    ])

    @allure.title('Проверка формирования заказа после внесения данных')
    @allure.description('Заполняем необходимые поля и проверяем, что появилось окно с заказом')
    def test_order_top_button(self, driver, name, surname, address, station, phone):
        driver.get("https://qa-scooter.praktikum-services.ru/")

        main_page = MainPage(driver)
        main_page.click_cookie_button()
        main_page.click_order_button(MainPage.order_button_top)

        order_page = OrderPage(driver)
        order_page.make_an_order_info(name, surname, address, station, phone)
        order_page.click_next_button()

        order_page.fill_order_details('05.12.2026', 'сутки', 'black')
        order_page.click_order_button()
        order_page.confirm_order()

        assert order_page.is_order_success_visible(), 'Окно с заказом не появилось'

    @pytest.mark.parametrize('button', [
        MainPage.order_button_top,
        MainPage.order_button_bottom
    ])

    @allure.title('Проверка кнопок для открытия окна с заказом')
    @allure.description('Нажимаем кнопки, которые находятся в верхних и нижних частях главной страницы, и проверяем, что открывается окно с заказом')
    def test_order_buttons_are_clicked(self, driver, button):
        driver.get("https://qa-scooter.praktikum-services.ru/")
        
        main_page = MainPage(driver)
        main_page.click_cookie_button()
        main_page.click_order_button(button)

        order_page = OrderPage(driver)
        assert order_page.is_opened(), 'Окно с формой для заказа не появилось'

    @allure.title('Проверка кликабельности лого "Самокат"')
    @allure.description('На странице с оформлением заказа нажимаем на кнопку с логотипом самоката и проверяем, что открывается главная страница')
    def test_if_scooter_logo_is_clickable(self, driver):
        driver.get("https://qa-scooter.praktikum-services.ru/order")

        main_page = MainPage(driver)
        main_page.click_scooter_logo()

        assert driver.current_url == "https://qa-scooter.praktikum-services.ru/" and driver.find_element(By.XPATH, "//div[contains(@class, 'Home_Header')]").is_displayed()


    @allure.title('Проверка открытия окна Яндекс Дзен при нажатии на логотип Яндекс')
    @allure.description('Нажимаем на логотип Яндекс и проверяем, что открывается новая вкладка с ссылкой Яндекс Дзен')
    def test_yandex_logo_opens_dzen(self, driver):
        driver.get('https://qa-scooter.praktikum-services.ru/')
        main_page = MainPage(driver)
        main_page.click_yandex_logo()

        WebDriverWait(driver, 10).until(expected_conditions.number_of_windows_to_be(2))
        driver.switch_to.window(driver.window_handles[1])

        WebDriverWait(driver, 10).until(expected_conditions.url_contains('dzen.ru'))
        assert 'dzen.ru' in driver.current_url
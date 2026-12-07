from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)

    def find(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    def click(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable(locator))
        element.click()

    def fill(self, locator, text):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator):
        return self.find(locator).is_displayed()

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_new_window(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(expected_conditions.number_of_windows_to_be(2))

    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def fill_and_press(self, locator, text, key):
        field = self.find(locator)
        field.clear()
        field.send_keys(text, key)

    def wait_for_url(self, part, timeout=10):
        WebDriverWait(self.driver, timeout).until(expected_conditions.url_contains(part))
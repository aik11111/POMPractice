from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage

class LoginPage(BasePage):
    # [로케이터]
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BTN      = (By.ID, "login-button")
    ERROR_MSG      = (By.CSS_SELECTOR, "[data-test='error']")

    # [동작]
    def login(self, username, password):
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)
        # 로그인 성공 시 다음 페이지 담당자 넘기기 (체이닝)
        return InventoryPage(self.driver)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)
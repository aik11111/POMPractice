from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductDetailPage(BasePage):
    # [로케이터]
    BACK_BTN = (By.ID, "back-to-products")
    # 상세 페이지 내부의 버튼 (리스트와 ID가 다를 수 있으니 확인 필요, 여기선 동일하다고 가정)
    REMOVE_BTN = (By.ID, "remove-sauce-labs-backpack")
    ADD_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")

    # [동작]
    def get_button_text(self):
        try:
            return self.get_text(self.REMOVE_BTN)
        except:
            return self.get_text(self.ADD_BTN)

    def click_back_to_list(self):
        self.click(self.BACK_BTN)
        # 여기서 InventoryPage를 import하면 순환참조 에러 날 수 있으니
        # 보통은 그냥 넘기거나, 함수 내부에서 import 합니다.
        # 이번엔 간단히 둡니다.
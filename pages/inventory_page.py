from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.product_detail_page import ProductDetailPage

class InventoryPage(BasePage):
    # [로케이터] 백팩 아이템 기준
    BACKPACK_ADD_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    BACKPACK_REMOVE_BTN = (By.ID, "remove-sauce-labs-backpack")
    BACKPACK_TITLE_LINK = (By.ID, "item_4_title_link") # 상세 페이지로 가는 링크

    # [동작]
    def click_add_to_cart(self):
        self.click(self.BACKPACK_ADD_BTN)
        return self # 페이지 안 바뀌니까 나 자신 반환

    def click_remove(self):
        self.click(self.BACKPACK_REMOVE_BTN)
        return self

    # 버튼에 뭐라고 써있는지 확인 (검증용)
    def get_backpack_button_text(self):
        # Add 버튼이 보이면 Add 리턴, Remove가 보이면 Remove 리턴
        # (실제로는 try-except나 findElements를 쓰지만, 여기선 단순화)
        try:
            return self.get_text(self.BACKPACK_REMOVE_BTN) # Remove 버튼 텍스트
        except:
            return self.get_text(self.BACKPACK_ADD_BTN) # Add 버튼 텍스트

    # 상세 페이지로 이동 (체이닝!)
    def go_to_detail_page(self):
        self.click(self.BACKPACK_TITLE_LINK)
        return ProductDetailPage(self.driver)
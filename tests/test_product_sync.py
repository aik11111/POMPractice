from pages.login_page import LoginPage

def test_product_button_sync(driver):
    # 1. 로그인
    driver.get("https://www.saucedemo.com/")
    inventory_page = LoginPage(driver).login("standard_user", "secret_sauce")

    inventory_page.wait_for_url("inventory.html")
    inventory_page.pause(2)

    # 2. [리스트] 'Add to cart' 클릭 -> 'Remove'로 변했는지 확인
    inventory_page.click_add_to_cart()
    assert inventory_page.get_backpack_button_text() == "Remove"
    inventory_page.pause(2)

    # 3. [상세 페이지 진입] 버튼 상태가 여전히 'Remove'인지 확인
    detail_page = inventory_page.go_to_detail_page()
    detail_page.wait_for_url("/inventory-item.html?id=4")
    assert detail_page.get_button_text() == "Remove"
    detail_page.pause(2)

    # 4. [상세 페이지] 뒤로 가기
    detail_page.click_back_to_list()
    inventory_page.wait_for_url("inventory.html")
    
    # 5. [리스트] 다시 돌아왔을 때도 'Remove'인지 확인
    assert inventory_page.get_backpack_button_text() == "Remove"
    inventory_page.pause(2)
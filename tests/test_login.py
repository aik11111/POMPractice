import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("username, password, expect_success", [
    ("standard_user", "secret_sauce", True),       # 성공 케이스
    ("locked_out_user", "secret_sauce", False),    # 실패 케이스 (잠김)
    ("problem_user", "secret_sauce", True),        # 성공 케이스
])
def test_login_scenarios(driver, username, password, expect_success):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    
# 로그인 수행 (inventory_page 객체 반환됨)
    next_page = login_page.login(username, password)

    login_page.pause(1)
    
    if expect_success:
        # [수정] BasePage에 만든 함수 사용!
        # "URL에 'inventory'가 포함될 때까지 기다려줘" (아주 읽기 쉽죠?)
        next_page.wait_for_url("inventory.html")
        
        assert "inventory.html" in driver.current_url

        next_page.pause(2)
    else:
        # 실패 케이스 로직...
        login_page.pause(2)
        pass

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
    
    if expect_success:
        # 로그인 성공 후 URL 확인
        inventory_page = login_page.login(username, password)
        assert "inventory.html" in driver.current_url
    else:
        # 로그인 실패 후 에러 메시지 확인
        login_page.login(username, password)
        error_msg = login_page.get_error_message()
        assert "Epic sadface" in error_msg
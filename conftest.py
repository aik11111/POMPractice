import pytest
from selenium import webdriver

# [핵심 변경] scope="module" 추가
# 이 파일(모듈)에 있는 테스트들이 끝날 때까지 브라우저를 유지합니다.
@pytest.fixture(scope="module")
def driver():
    print("\n[System] 브라우저 옵션 설정 중... (팝업/경고 차단)")
    
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
        "autofill.profile_enabled": False,
        "safebrowsing.enabled": False
    }
    options.add_experimental_option("prefs", prefs)
    
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-infobars")
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(3)
    
    yield driver
    
    print("\n[System] 테스트 종료. 브라우저를 닫습니다.")
    driver.quit()
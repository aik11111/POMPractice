import pytest
from selenium import webdriver

@pytest.fixture(scope="module")
def driver():
    print("\n[System] 브라우저 옵션 설정 중... (팝업/경고/비밀번호 유출 알림 차단)")
    
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    # [★ 중요 추가] Chrome의 비밀번호 유출 감지 기능 자체를 비활성화 (가장 강력함)
    options.add_argument("--disable-features=PasswordLeakDetection")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
        "autofill.profile_enabled": False,
        "safebrowsing.enabled": False,
        
        # [★ 추가] 비밀번호 유출 감지 설정 끄기 (이중 차단)
        "profile.password_manager_leak_detection": False, 
        "safebrowsing.enhanced": False 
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
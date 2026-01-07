from Base.InitiateDriver import startBrowser,closeBrowser
from Library.ConfigRender import elementsRead

def test_validate_login():
    driver = startBrowser()
    driver.find_element("name", elementsRead('Registration', 'username')).send_keys("varenmusic")
    driver.find_element("name", elementsRead('Registration', 'password')).send_keys("dhruba.9810958122?")
    driver.find_element("xpath", "//button[@type = 'submit']").click()

    import time
    time.sleep(10)

    closeBrowser()
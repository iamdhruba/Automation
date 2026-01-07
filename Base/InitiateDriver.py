from selenium.webdriver import Edge,Chrome,Firefox
from Library.ConfigRender import configRead
from selenium.webdriver import Chrome

def startBrowser():
    global driver

    if configRead('Details', 'Browser') == 'Chrome':
        driver = Chrome()
    elif configRead('Details', 'Browser') == 'Edge':
        driver = Edge()
    else:
        driver = Firefox()

        
    driver.get(configRead('Details', 'API_URL'))
    driver.maximize_window()
    return driver

def closeBrowser():
    driver.close()      
    driver.quit()

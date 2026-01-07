# from Base.InitiateDriver import startBrowser, closeBrowser

# def test_validate_registration():
#     driver = startBrowser()
#     driver.find_element("xpath", "//input[@name='firstname']").send_keys("Dhruba")
#     driver.find_element('xpath', "//input[@name='lastname']").send_keys("Chaudhary")

#     driver.find_element('name','birthday_day').send_keys('24')
#     driver.find_element('name','birthday_month').send_keys('May')
#     driver.find_element('name','birthday_year').send_keys('2002')

#     driver.find_element('xpath', "//input[@value='2']").click()

#     driver.find_element('xpath', "//input[@aria-label='Mobile number or email']").send_keys('dhrubarajchaudhary498@gmail.com')

#     driver.find_element('xpath', "//input[@aria-label='New password']").send_keys('dhruba@123')

#     # driver.find_element('xpath', "//button[@type='submit']").click()

#     # import time 
#     # time.sleep()

#     closeBrowser()

# def test_invalid_registration():
#     driver = startBrowser()
#     driver.find_element("xpath", "//input[@name='firstname']").send_keys("")
#     driver.find_element('xpath', "//input[@name='lastname']").send_keys("")
#     driver.find_element('xpath', "//input[@aria-label='Mobile number or email']").send_keys("invalidemail@gmail.com")
#     driver.find_element('xpath', "//input[@aria-label='New password']").send_keys("Invalid@123")
#     # import time
#     # time.sleep(5)
#     closeBrowser()
    
'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep

o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()'''

# 3.name:

'''
1.it is also one kind of locator
2.mostly used in login form,registrations

'''

#example-1

'''driver.get("https://practicetestautomation.com/practice-test-login/")
driver.find_element("name","username").send_keys("student")
driver.find_element("name","password").send_keys("Password123")
driver.find_element("class name","btn").click()
sleep(3)
driver.quit()'''
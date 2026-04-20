# 1.id:
'''
1.locate web element
2.locates elements using id attribute
3.first priority is given to id locator'''

# with importing :
# SYNTAX-1: driver.find_element(By.ID,"id value")

# without importing
# syntax-2: driver.find_element("id","id value")

# advantage:
'''
1.it is unique
2.it is fast'''

# example:

'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep

o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()
'''
# example-1: here we are finding the location and entering the value ramya in first name

'''driver.get("https://demoqa.com/automation-practice-form")
sleep(3)
driver.find_element("id","firstName").send_keys("ramya")
sleep(3)
driver.quit()'''

# example-2:

'''driver.get("https://demoqa.com/automation-practice-form")
sleep(3)
driver.find_element("id","firstName").send_keys("ramya")
driver.find_element("id","lastName").send_keys("paladugula")
driver.find_element("id","userEmail").send_keys("ramyapaladugula@gmail.com")
driver.find_element("id","gender-radio-2").click()  # click() to select radio buttons
driver.find_element("id","userNumber").send_keys("9876543299")
sleep(3)
driver.quit()'''

# ----------------------------------------------------------------------------------------------

# web element methods():
'''-----------------------'''
# 1.send_keys():
'''
1.we use this to enter data inside the located element
2.one argument---->"value"
'''

# syntax:send_key("value")
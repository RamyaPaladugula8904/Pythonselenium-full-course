'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep

o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()'''

#2.class name:

'''
1.Class name locator is used to identify a web element using its class attribute in HTML.
2.It is used when the class value is unique and stable'''


# How It Works Internally
'''
1️⃣ Selenium scans the webpage
2️⃣ It checks all elements having class="form-control"
3️⃣ It returns the first matching element
4️⃣ Then we can perform actions like:

send_keys()
click()
clear()
get_attribute()'''

#example-1:

'''driver.get("https://testautomationpractice.blogspot.com/")
sleep(3)
driver.find_element("class name","form-control").send_keys("ramya")
sleep(3)
driver.find_element("class name","wikipedia-search-input").send_keys("automation")
sleep(3)
driver.find_element("class name","start").click()
sleep(3)
title = driver.find_element("class name","title")
print(title.text)     #it print title in o/p and type = text so we gave text here

'''

#example-2:

'''driver.get("https://demowebshop.tricentis.com/register")
sleep(3)
driver.find_element("class name","ico-register").click()    #class name it give "first matching element".so next on wards i take id for lastname and email,beacuse class name is same fr all 3
driver.find_element("id","gender-female").click()           # class is not this so i take id
driver.find_element("class name","single-line").send_keys("ramya")
driver.find_element("id","LastName").send_keys("paladugula")
driver.find_element("id","Email").send_keys("ramya@gmail.com")
driver.find_element("class name","password").send_keys("123456789")
driver.find_element("id","ConfirmPassword").send_keys("123456789")
driver.find_element("class name","register-next-step-button").click()
sleep(3)
driver.quit()'''


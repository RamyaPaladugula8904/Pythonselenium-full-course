'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep

o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()'''

# 4.partial link text:

# it is  also same like link text .
# but instead of giving full name, we give partial name

'''
1.it uses the partial text of the link
* insted of giving the full text in the link we can give partially means halif text
2.it is also case sensitive
3.when the text is so long we use this
'''

'''driver.get("https://demowebshop.tricentis.com/login")
sleep(2)
driver.find_element("partial link text","Privacy").click()
sleep(3)
driver.find_element("partial link text","products list").click()
sleep(3)
driver.find_element("partial link text","Books").click()
sleep(3)
driver.find_element("partial link text"," downloads").click()
sleep(3)
driver.quit()'''

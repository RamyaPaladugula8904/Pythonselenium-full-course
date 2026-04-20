'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()'''

#4.link text: it is used only for anchor tags

'''
1.it works on visible text
2.Link Text is a locator used to identify a anchor tag <a>
3.it works only on link
4.it is a case sensitive'''

# when to use this link text.

'''
5.when text is unique and stable. we use this link text
'''

#example-1:

'''driver.get("https://demowebshop.tricentis.com/register")
sleep(3)
driver.find_element("link text","Register").click()
sleep(3)
driver.find_element("link text","Wishlist").click()
sleep(2)
driver.find_element("link text","Sitemap").click()
sleep(2)
driver.find_element("link text","Recently viewed products").click()
sleep(2)
driver.quit()
'''

#example-2

'''driver.get("https://www.w3schools.com/python/default.asp")
sleep(2)
driver.find_element("link text","PYTHON").click()
sleep(2)
driver.find_element("link text","Python HOME").click()
driver.find_element("link text","Python Intro").click()
sleep(2)
driver.find_element("link text","Python Syntax").click()
sleep(2)
driver.back()      #  go back from python
driver.find_element("link text","SQL").click()    #  now sql will open
sleep(2)
driver.find_element("link text","SQL Where").click()
sleep(2)
driver.forward()     # move forward
driver.find_element("link text","HTML").click()  # html will open
sleep(2)


driver.quit()'''

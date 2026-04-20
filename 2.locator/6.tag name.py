'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()'''

# 5.Tag name:

'''
1.it is an html tag names
2.with the help of tags we can find elements
'''

#example-1:
'''
driver.get("https://testautomationpractice.blogspot.com/")
sleep(3)
h1 = driver.find_element("tag name","h1")
print(h1.text)

button = driver.find_element("tag name","button")
button.click()

buttons = driver.find_elements("tag name","button")
print(len(buttons))

# for button in buttons:
#     button.click()
#     sleep(2)

p = driver.find_elements("tag name","p")   # how many  paragaph tags are there we are finding using for loop

print(len(p))
for p_text in p:
    print(p_text.text)

driver.quit()'''
#-------------------------------------------------------------------------------------------------
#
'''
driver.get("https://the-internet.herokuapp.com/")
a = driver.find_element("tag name","h1")
print(a.text) ''' #o/p: Welcome to the-internet

#
'''
driver.get("https://the-internet.herokuapp.com/")
b = driver.find_element("tag name","h2")
print(b.text) '''  #o/p: Available Examples

#
'''
driver.get("https://example.com/")
a = driver.find_element("tag name","a")
print(a.text)''' # o/p: Learn more

#
'''
driver.get("https://example.com/")
a=driver.find_elements("tag name","h1")
print(a)
for i in a:
    print(i.text)'''

#
'''driver.get("https://www.python.org/")
sleep(3)
a = driver.find_elements("tag name","footer")
print(a)
print(len(a))
for i in a:
    print(i.text)
'''

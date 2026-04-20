# from selenium.webdriver import Chrome, ChromeOptions
# from time import sleep
# o = ChromeOptions()
# o.add_experimental_option("detach", True)
# driver = Chrome(options=o)
# driver.maximize_window()

url1 = "https://testautomationpractice.blogspot.com/"
url2 = "https://the-internet.herokuapp.com/dynamic_controls"

#1.action methods:
#send keys(),click(),clear()
'''
driver.get(url1)
name = driver.find_element("id","name")
name.send_keys("ABC")
sleep(3)
name.clear()
sleep(3)
name.send_keys("XYZ")
sleep(3)

textarea = driver.find_element("id","textarea")
textarea.send_keys("This is manual testing class")
sleep(2)
textarea.clear()
sleep(2)
textarea.send_keys("This is Automation Testing class")
sleep(3)
'''

#---------------------------------------------------------------------------------------

#validation method:

# is_displayed:

#whatever you gave if it is present in displayed in webpage means it give output as true
# if whatever tag u gave it is present in html.but not visible in webpage .then it give result as false
'''
driver.get(url1)
text_ = driver.find_element("xpath","//span[text()='For Selenium, Cypress & Playwright']")
print(text_.is_displayed())   #o/p : is true because the text is visible in webpage

h2 = driver.find_element("xpath","//h2[text()='Pages']")
print(h2.is_displayed())'''    #o/p is false because pagae is visible in html .but not visible in webpage.


#is_enabled()

'''
driver.get(url1)
name = driver.find_element("id","name")
print(name.is_enabled())

checkbox = driver.find_element("id","sunday")
print(checkbox.is_enabled())

driver.get(url2)
textbox = driver.find_element("xpath","//form[@id='input-example']/input")   # by using child we find this.1st we identify parent then we find child
print(textbox.is_enabled())'''


#is_selected

'''
driver.get(url1)
male = driver.find_element("id","male")
print(male.is_selected())

female = driver.find_element("id","female")
female.click()
sleep(2)
print(female.is_selected())

sunday = driver.find_element("id","sunday")
sunday.click()
sleep(2)
print(sunday.is_selected())

monday = driver.find_element("id","monday")
print(monday.is_selected())'''


#------------------------------------------------------------------------------------------------------------
#Location and size methods and rect


#location:
'''
driver.get(url1)
start = driver.find_element("css selector",".start")
print(f"location of start button : {start.location}")

text1 = driver.find_element("xpath","//h2[text()='Mouse Hover']")
print(f"location of text1 : {text1.location}")

link = driver.find_element("link text","Udemy Courses")
print(f"location of link : {link.location}")

#size:

print(f"size of start button : {start.size}")
print(f"size of text1 : {text1.size}")
print(f"size of link : {link.size}")

#rect:
#rect : it give both location and size

print(f"rect of start button : {start.rect}")
print(f"rect of text1 : {text1.rect}")
print(f"rect of link : {link.rect}")

driver.quit()'''


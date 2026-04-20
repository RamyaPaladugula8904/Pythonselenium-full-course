#LOCATORS

'''
1.WE USE LOCATORS TO LOCATE THE ELEMENTS
2.TO PERFORM ACTIONS ON WEB ELEMENTS I USE LOCATORS

'''

#THRE ARE 2 METHODS:

#THIS COME UNDER WEB DRIVER METHODS ONLY

#1.find_element() :

'''
1.locates single element
2.return single element
3..return type is web element

0 elements----------->
'''

# 2.find_elements()
'''
1.locates one or more than one element
2.return multiple elements
2.return type is list
'''
#-------------------------------------------------------------------------------------

#we have 8 locators:
#all these locators are present inside the (By class)
# first  4 locators we called it as direct locators (value i provide directly here)
#5,6 are visible text locators (link text,partial text)
#7,8 are expression
'''
1.id
2.class name
3.name
4.tagname
5.link text
6.partial link
7.css selectors
8.xpath'''

#-----------------------------------------------------------------------------

#in 2 methods we can find elements with import and without importing
# to find multiple elements we use this

#with importing :
#----------------
#SYNTAX:
'''from selenium.webdriver.common.by. import By
driver.find_element(By.LOCATOR_NAME,"locators value")'''


#without importing:
#syntax:
'''driver.find_element("locator name","locator value)'''

#-----------------------------------------------------------------------------------------------

#1.id:
'''
1.locate web element
2.locates elements using id attribute
3.first priority is given to id locator'''
 
#with importing :
# SYNTAX-1: driver.find_element(By.ID,"id value")

# without importing
# syntax-2: driver.find_element("id","id value")

#advantage:
'''
1.it is unique
2.it is fast'''

#example:

'''from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)
driver.maximize_window()
'''
# example-1: here we are finding the location and entering the value ramya in first name

'''driver.get("https://demoqa.com/automation-practice-form")
sleep(3)
driver.find_element("id","firstName").send_keys("ramya")
sleep(3)
driver.quit()'''

#example-2:

'''driver.get("https://demoqa.com/automation-practice-form")
sleep(3)
driver.find_element("id","firstName").send_keys("ramya")
driver.find_element("id","lastName").send_keys("paladugula")
driver.find_element("id","userEmail").send_keys("ramyapaladugula@gmail.com")
driver.find_element("id","gender-radio-2").click()  # click() to select radio buttons
driver.find_element("id","userNumber").send_keys("9876543299")
sleep(3)
driver.quit()'''


#----------------------------------------------------------------------------------------------

#web element methods():
'''-----------------------'''
#1.send_keys():
'''
1.we use this to enter data inside the located element
2.one argument---->"value"
'''

#syntax:send_key("value")

#-------------------------------------------------------------------------------------------------------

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


#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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

#----------------------------------------------------------------------------------------------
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

#-------------------------------------------------------------------------------------------

# 4.partial link text: it is  also same like link text . but insted of giving full name, give partial name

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

#-----------------------------------------------------------------------------------------------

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

p = driver.find_elements("tag name","p")   # how many  paragraph tags are there we are finding using for loop
print(len(p))
for p_text in p:
    print(p_text.text)

driver.quit()'''

#------------------------------------------------------------------------------------------

# 6.css locator:

#example-1

#here we are replaceing abc with xyz

'''driver.get("https://testautomationpractice.blogspot.com/")
sleep(3)
name = driver.find_element("css selector","#name")  # here # represent id
name.send_keys("ABC")
sleep(2)
name.clear()

name = driver.find_element("css selector",".form-control") # here (.) represent class
name.send_keys("xyz")
sleep(2)
'''
#input tag:

'''driver.get("https://testautomationpractice.blogspot.com/")
input_tags = driver.find_element("css selector","input")
print(len(input_tags))'''

# example-2:

# here we are identifing h1 tag.by using all the class names.
#before examples we take only on e class name.
# but now we are taking all  the classes infornt of the class name we are writing (.) means dot represent class here

'''url2 = "https://artoftesting.com/samplesiteforselenium?utm_source=chatgpt.com"
driver.get(url2)
h1 = driver.find_element("css selector",".gb-headline.gb-headline-a55ce89a.gb-headline-text") #all the classes we take here
print(h1.text)
sleep(2)'''
#
#example-3:

# here we are clicking submit button.
# submit button has 3 attributes,in the web page id,style,title
#by using tytle we are clicking.
#how to write means in place of value.write button[title='Hovering over me!!']

'''url2 = "https://artoftesting.com/samplesiteforselenium?utm_source=chatgpt.com"
driver.get(url2)
submit = driver.find_element("css selector","button[title='Hovering over me!!']")
submit.click()
sleep(3)'''

#example-4:

#thise is for checkbox
# we have 4 attributes for check box (id,value,type,name) among them we take any 2
# by using both value and type we are clicking check box
#why input means.the tag of checkbox is input

# checkbox = driver.find_element("css selector","input[type='checkbox'][value='Automation']")
# checkbox.click()
# sleep(3)

#example-5

# this is also a checkbox
#but here we take class name
# class name for male and female is same
# here also it give 1st matching record.so it select male

'''url1 = "https://testautomationpractice.blogspot.com/"
driver.get(url1)
driver.find_element("css selector","input[class='form-check-input']").click()
sleep(3)
'''

#here we are fing all the check boxes
#to find that we are using for loop
#all checkboxes having common type attribute

'''all_checkboxes = driver.find_elements("css selector","input[type='checkbox']")
for checkbox in all_checkboxes:
    checkbox.click()
    sleep(2)'''


#we want only days so we are ging class and type attributes
#class name is different for selecting days

'''days_checkboxes = driver.find_elements("css selector","input[class='form-check-input'][type='checkbox']")
for checkbox in days_checkboxes:
    checkbox.click()
    sleep(2)
    driver.quit()'''
# here we get only days_checkboxes howmany are there








# from selenium.webdriver import Chrome, ChromeOptions
# from time import sleep
# o = ChromeOptions()
# o.add_experimental_option("detach", True)
# driver = Chrome(options=o)
# driver.maximize_window()
#
# url1 = "https://testautomationpractice.blogspot.com/"
# url2 = "https://artoftesting.com/samplesiteforselenium?utm_source=chatgpt.com"

#example-1

#here we are replaceing abc with xyz

'''
driver.get("https://testautomationpractice.blogspot.com/")
sleep(3)
name = driver.find_element("css selector","#name")  # here # represent id
name.send_keys("ABC")
sleep(2)
name.clear()

name = driver.find_element("css selector",".form-control") # here (.) represent class
name.send_keys("xyz")
sleep(2)
'''
#------------------------------------------------------------------------------------------

#input tag:

'''driver.get("https://testautomationpractice.blogspot.com/")
input_tags = driver.find_element("css selector","input")
print(len(input_tags))'''

#------------------------------------------------------------------------------------------

# example-2:

# here we are identifing h1 tag.by using all the class names.
#before examples we take only one class name.
# but now we are taking all  the classes infornt of the class name we are writing (.) means dot represent class here

'''
url2 = "https://artoftesting.com/samplesiteforselenium?utm_source=chatgpt.com"
driver.get(url2)
h1 = driver.find_element("css selector",".gb-headline.gb-headline-a55ce89a.gb-headline-text") #all the classes we take here
print(h1.text)
sleep(2)'''

#------------------------------------------------------------------------------------------
#example-3:

# here we are clicking submit button.
# submit button has 3 attributes,in the web page id,style,title
#by using title we are clicking.
#how to write means in place of value.write button[title='Hovering over me!!']

'''url2 = "https://artoftesting.com/samplesiteforselenium?utm_source=chatgpt.com"
driver.get(url2)
submit = driver.find_element("css selector","button[title='Hovering over me!!']")
submit.click()
sleep(3)'''

#------------------------------------------------------------------------------------------
#example-4:

#thise is for checkbox
# we have 4 attributes for check box (id,value,type,name) among them we take any 2
# by using both value and type we are clicking check box
#why input means.the tag of checkbox is input

'''
checkbox = driver.find_element("css selector","input[type='checkbox'][value='Automation']")
checkbox.click()
sleep(3)'''

#------------------------------------------------------------------------------------------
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

#here we are finding all the check boxes
#to find that we are using for loop
#all checkboxes having common "type" attribute
#input is a tag

'''
driver.get(url2)
all_checkboxes = driver.find_elements("css selector","input[type='checkbox']")
for checkbox in all_checkboxes:
    checkbox.click()
    sleep(2)'''


#we want only days so we are giving class and type attributes
#class name is different for selecting days

'''
days_checkboxes = driver.find_elements("css selector","input[class='form-check-input'][type='checkbox']")
for checkbox in days_checkboxes:
    checkbox.click()
    sleep(2)
    driver.quit()'''
# here we get only days_checkboxes howmany are there

#------------------------------------------------------------------------------------------------------------------------------


#example:
#insted of using partial link text we can write like this using these 3
'''
1.start with(^)
2.ends with($)
3.continue(*)'''

#starts with(^)
#here we see starts with(^) means starting few letters

'''
driver.get(url2)
driver.find_element("css selector","button[id^='idOf']").click()
sleep(3)

driver.get(url2)
driver.find_element("css selector","input[id^='fem']").click()
sleep(3)'''

#partial name ichina appudu.word start with find cheyadaniki (^) istham
#actual word is idOfButton
# partially we take idOf (this is starting to find that i gave (^)


#ends with($):

'''
driver.get(url2)
driver.find_element("css selector","input[class$='mation']").click()
sleep(3)'''

'''driver.get(url2)
driver.find_element("css selector","input[class$='mance']").click()
sleep(3)'''


#continue(*):
#continue means we can take starting,ending,in between any text in the word

'''driver.get(url2)
h1 = driver.find_element("css selector","h1[class*='gb-headline-a55c']")
print(h1.text)'''

'''driver.get(url2)
name = driver.find_element("css selector","input[name*='stNa']").send_keys("abcd")
sleep(3)'''

#--------------------------------------------------------------------------------------------

#1.parent child relationship
#2.direct child

#parent child relationship:

#1.here div is parent tag
#2. inside dive p tag is there that is child tag
#3.if u want 1st p tag means
#4.first give class name of div (.entry-content) we want 1st paragaph for that
#5.beside of class name give some space give child tag p
#now u run means u get output of 1st paragraph immediatly present after the div tag

# space means it go 1 level inside in that p.it take 1st p

'''
driver.get(url2)
text1 = driver.find_element("css selector", ".entry-content p")
print(text1.text)    # space means it go 1 level inside parent tag
sleep(2)'''

'''
driver.get(url2)
text2 = driver.find_element("css selector",".entry-content div p")
print(text2.text)
'''


#direct child:

#direct child means immediate child next to parent
#(>) greater than symbol represent direct child

'''
driver.get(url2)
text3 = driver.find_element("css selector",".entry-content > div")
print(text3.text)'''

'''
driver.get(url2)
text4 = driver.find_element("css selector","#commonWebElements > p")
print(text4.text)
'''

'''driver.get(url2)
text5 = driver.find_element("css selector","#commonWebElements > form")
print(text5.text)'''

'''driver.get(url2)
text6 = driver.find_element("css selector","#AlertBox > p")
print(text6.text)'''

#--------------------------------------------------------------------------------------------------------------------


#siblings:

# 1.adjacent sibling
# 2.general sibling

#1.adjacent sibling means :

#Adjacent sibling means selecting the element that comes immediately after another element (next element only) and has the same parent.
# (+) belongs to adjacent sibling

'''driver.get(url2)
text7 = driver.find_element("css selector",".entry-content > p + p")
print(text7.text)'''

'''
driver.get(url2)
text8 = driver.find_element("css selector","#idOfDiv + p")
print(text8.text)'''

#general sibling:

#General sibling means selecting all elements that come after another element and have the same parent.
# it denotes symbol (~)

'''driver.get(url2)
text9 = driver.find_element("css selector","#idOfDiv ~ form")
print(text9.text)

text10 = driver.find_elements("css selector","#idOfDiv ~ form")
for text_ in text10:
    print(text_.text)

text11 = driver.find_elements("css selector","#idOfDiv ~ p")
for text_ in text11:
    print(text_.text)
'''

#-----------------------------------------------------------------------------------------------------------------------

# first child
#last child


#first child:

#First-child = The first element inside a parent.

# 👉 Think like a family.
# Parent = Father/Mother
# Children = Kids
# First child = The first kid

'''text12 = driver.find_element("css selector",".entry-content p:first-child")
print(text12.text)'''

#last child:
#It selects the last element inside a parent.
#Last child = The last element inside a parent element.

'''text13 = driver.find_element("css selector",".entry-content div:last-child")
print(text13.text)'''

#nth-child:
'''
text14 = driver.find_element("css selector","#commonWebElements p:nth-child(2)")
print(text14.text)
'''
'''driver.quit()'''


#disadvntage in css selector:

# we cannot go
# from back to top
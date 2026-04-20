#action chains
#ACTIONS PERFORMED USING MOUSE


'''
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains       #import actionchains to perform mouse actions
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()
'''
url1 = "https://testautomationpractice.blogspot.com/?m=1"

#click():

'''
driver.get("https://www.google.com/")
sleep(3)
a=driver.find_element("xpath","//a[.='Gmail")
A = ActionChains(driver)
A.clcik(a).perform()'''

#1.mouse hover:
#for mouse hover we use : move_to_element()

'''
driver.get(url1)
sleep(3)
actions = ActionChains(driver)  #this line is important perform action on chrome
start = driver.find_element("xpath","//button[text()='START']")
actions.move_to_element(start).perform() #perform is compalasary
sleep(3)

mouse_hover = driver.find_element("xpath","//button[text() = 'Point Me']")
actions.move_to_element(mouse_hover).perform()
sleep(3)'''


#2.right click :
#for this we use : context_click()

#home action is perfroming
#example-1
'''
driver.get(url1)
sleep(3)
actions = ActionChains(driver)
home = driver.find_element("link text","Home")
actions.context_click(home).perform()  # perform is complasary.without this action will not done
sleep(3)

#performing right click on download files:
#example:

files = driver.find_element("link text","Download Files")
actions.context_click(files).perform()
sleep(4)'''

#3.double click:
# we use : double_click()
'''
driver.get(url1)
sleep(3)
actions = ActionChains(driver)
copy_text = driver.find_element("xpath","//button[text()='Copy Text']")
actions.double_click(copy_text).perform()
sleep(4)
'''

#4.drag and drop:
'''
driver.get(url1)
actions = ActionChains(driver)
dragged = driver.find_element("id","draggable")
droppable = driver.find_element("id","droppable")
actions.drag_and_drop(dragged,droppable).perform()
sleep(3)
'''

#driver.quit()

####################################################################################################################################################
#in detailed by arbin mam

#actionchains:-
#to do mouse actions we use action chains
#for that we need to import actionchains class
'''
from selenium.webdriver.common.action_chains import ActionChains
A=ActionChains(driver) 
'''

#list of actionchains:-
'''
1.click()
2.double_click()
3.context_click()---->right click
4.move_to_element()---->mouse hover
5.move_by_offset()------>hover mouse to specific x,y cordinates
6.move_to_element_with_offset()----->hover mouse to specific x,y cordinates inside a webelement take 3 arguments
7.click and hold()
8.pause()
9.release()
10.drag and drop()
11.drag and drop by offset
12.send_keys()
13.send_keys_to_element()
14.scroll_to_element()
15.scroll_by_amount()
'''

from selenium import webdriver
from time import sleep
from selenium.webdriver.common.action_chains import ActionChains
driver=webdriver.Chrome()
driver.maximize_window()


#1.click():-
#syntax:
'''objectname.click(webelement)'''

'''
driver.get("https://www.google.com/")
a = driver.find_element("xpath","//a[text()='Gmail']")
A = ActionChains(driver)    #------>manditory line
A.click(a).perform()  #-----------> .perfrom() compalsary then only it work
'''

'''
driver.get("https://www.geeksforgeeks.org/python/action-chains-in-selenium-python/")
sleep(2)
b = driver.find_element("xpath","(//span[.='click'])[4]")
action = ActionChains(driver)
action.click(b).perform()
sleep(3)'''


#double_click():
#syntax:-
'''objectname.double_click(webelement)'''

'''
driver.get("https://www.geeksforgeeks.org/")
sleep(3)
a = driver.find_element("link text","Courses")
actions = ActionChains(driver)
actions.double_click(a).perform()
sleep(3)'''

'''
driver.get("https://demoqa.com/buttons")
sleep(3)
a = driver.find_element("xpath","//button[text()='Double Click Me']")
sleep(3)
actions = ActionChains(driver)
actions.double_click(a).perform()
sleep(2)
'''

#3.context_click():-
#it is used to perform right click
#syntax:-
'''objectname.context_click(webelement)'''

'''
driver.get("https://demoqa.com/buttons")
sleep(3)
a = driver.find_element("id","rightClickBtn")
actions = ActionChains(driver)
actions.context_click(a).perform()
sleep(3)'''


#4.movie_to_element():-
#it is used to perform hover actions
#syntax:-
'''objectname.move_to_element(webelement)'''

'''
driver.get("https://www.amazon.in/")
sleep(3)
a = driver.find_element("id","nav-link-accountList")
actions = ActionChains(driver)
actions.move_to_element(a).perform()
sleep(3)'''

'''
driver.get("https://testautomationpractice.blogspot.com/?m=1")
a = driver.find_element("xpath","//button[text()='Point Me']")
sleep(2)
actions = ActionChains(driver)
actions.move_to_element(a).perform()
sleep(2)'''


#5.move_by_offset():-
#hover the mouse to a specific x and y cordinates
#accept 2 arguments
#syntax:-
'''object.move_by_offset(x,y)'''

'''
driver.get("https://www.instagram.com/?hl=en")
sleep(2)
actions =ActionChains(driver)
actions.move_by_offset(1151,97).perform()
sleep(5)'''

'''
driver.get("https://www.flipkart.com/")
sleep(6)
actions =ActionChains(driver)
actions.move_by_offset(1000,500).perform()
sleep(3)'''



#6.move_to_element_with_offset():-
#hover the mouse to a specific x and y cordinates inside a webelement
#accept 3 arguments
#syntax:-
'''object.move_to_element_with_offset(webelement,x,y)'''


'''
driver.get("https://www.amazon.in/")
sleep(3)
a = driver.find_element("xpath","//span[contains(text(),'Account & Lists')]")
actions = ActionChains(driver)
actions.move_to_element_with_offset(a,9,5).perform()
sleep(5)
'''


#7.click and hold():-
#syntax:-
'''objectname.click_and_hold(webelement)'''


'''
driver.get("https://yonobusiness.sbi.bank.in/yonobusinesslogin")
sleep(4)

actions=ActionChains(driver)

driver.find_element("id","password").send_keys("12345")
sleep(3)
a=driver.find_element("xpath","//img[@class='ng-star-inserted']")

actions.click_and_hold(a).perform()
sleep(4)'''


#8.pause():-
#to pause for some time before doing next action
#syntax:-
'''objectname.pause(seconds)'''

#9.release():-
#release the mouse button after holding it
#used after click_and_hold()
#syntax:-
'''objectname.release(webelement)'''


#example for both:-
'''
driver.get("https://yonobusiness.sbi.bank.in/yonobusinesslogin")
sleep(2)

actions = ActionChains(driver)

driver.find_element("id","password").send_keys("12345678")
a = driver.find_element("xpath","//img[@class='ng-star-inserted']")
sleep(3)

actions.click_and_hold(a).pause(5).release().perform()
sleep(3)'''



#10.drag and drop():-
#it has 2 arguments
# #source element----->an element which is being dragged
#target element -------> the place where element is dropped

#syntax:-
'''objectname.drag_and_drop(source,target)'''

'''
driver.get("https://demoqa.com/droppable")
sleep(3)
source = driver.find_element("id","draggable")
target = driver.find_element("id","droppable")
sleep(4)
a = ActionChains(driver)
a.drag_and_drop(source,target).perform()
sleep(4)'''


#drag and drop by offset:-

#accept 3 arguments:
#source element--------->am element which is being dragged
# x--------------------->distance from left edge of the page to where u want to drop
# y--------------------->distance from top edge of the place to where u want to drop

#syntax:-
'''objectname.drag_and_drop_by_offset(source,x,y)'''

'''
driver.get("https://demoqa.com/droppable")
sleep(3)
source = driver.find_element("id","draggable")
action = ActionChains(driver)
action.drag_and_drop_by_offset(source,250,80).perform()
sleep(4)'''



#12.send_keys:-
#syntax:-
'''objectname.send_keys("value")'''

'''
driver.get("https://www.amazon.in")
sleep(5)
b = driver.find_element("id","twotabsearchtextbox")
action = ActionChains(driver)
action.click(b).pause(5).send_keys("iphone").perform()
sleep(4)'''


#13.send_keys_to_element():-

#it is used to write or enter the data
#accept two arguments:-

# 1st------------>the element in which you want to enter the data
# 2nd------------>the value in which i have to enter in that element

# syntax:-
'''objectname.send_keys_to_element(element,"value")'''

'''
driver.get("https://www.flipkart.com/")
sleep(2)
b = driver.find_element("name","q")
action = ActionChains(driver)
action.send_keys_to_element(b,"Mackbook").perform()
sleep(3)'''


'''
driver.get("https://www.amazon.in")
sleep(3)

a = driver.find_element("id","twotabsearchtextbox")
b = driver.find_element("id","nav-search-submit-button")

action = ActionChains(driver)

action.send_keys_to_element(a,"macbook").pause(5).click(b).perform()
sleep(5)'''



#14.scroll_to_element():-

#it is used to perform scroll action
#it will scroll till the specified element becomes visible on page

#syntax:-
'''objectname.scroll_to_element(webelement)'''

'''
driver.get("https://www.amazon.in/")
sleep(4)
a=driver.find_element("xpath","//a[text()='Sell on Amazon']")
action=ActionChains(driver)
action.scroll_to_element(a).perform()
sleep(4)
'''

#15.scroll_by_amount():

#it is used to perform scroll action
#it scroll the webpage by a specific distance

'''
driver.get("https://www.amazon.in/")
sleep(4)
action=ActionChains(driver)
action.scroll_by_amount(0,2000).perform()
sleep(4)
action.scroll_by_amount(0,-800).perform()
sleep(4)
'''

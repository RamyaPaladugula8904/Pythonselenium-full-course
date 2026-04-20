'''
from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()
'''
# 1.id:

'''driver.get("https://demoqa.com/automation-practice-form")
sleep(3)
driver.find_element("id","firstName").send_keys("ramya")
sleep(3)
driver.find_element("id","lastName").send_keys("paladugula")
sleep(3)
driver.find_element("id","userEmail").send_keys("ramya@gmail.com")
driver.find_element("id","gender-radio-2").click()
sleep(3)
driver.find_element("id","userNumber").send_keys("9876543298")
sleep(3)
driver.find_element("id","subjectsInput").send_keys("practice selenium")
driver.quit()'''

#2.class name:

'''
driver.get("https://www.wikipedia.org/")
sleep(3)
driver.find_element("id","searchInput").send_keys("python selenium")
sleep(3)
driver.find_element("class name","pure-button.pure-button-primary-progressive").click()
sleep(3)
'''

#example-2
'''
driver.get("https://www.orangehrm.com/")
sleep(3)
driver.find_element("class name","email.text.tryit-email").send_keys("ramya@gmail.com")
sleep(3)
driver.find_element("class name","action.btn.btn-ohrm.btn-tryit-free").click()
sleep(3)'''

#example-3:

'''driver.get("https://www.saucedemo.com/")
sleep(3)
driver.find_element("class name","input_error.form_input").send_keys("ramya")
sleep(3)
driver.find_element("id","password").send_keys("1234")
sleep(3)
driver.find_element("class name","submit-button").click()
sleep(3)'''

#3.name:

#example-1
'''
driver.get("https://www.saucedemo.com/")
sleep(3)
driver.find_element("name","user-name").send_keys("pavan")
sleep(3)
driver.find_element("name","password").send_keys("1234")
sleep(3)'''

#example-2:
'''
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
sleep(3)
driver.find_element("name","username").send_keys("admin")
driver.find_element("name","password").send_keys("admin123")
sleep(3)'''

#4.tagname:

'''
driver.get("https://the-internet.herokuapp.com/")
a = driver.find_element("tag name","h1")
print(a.text) ''' #o/p: Welcome to the-internet



'''
driver.get("https://the-internet.herokuapp.com/")
b = driver.find_element("tag name","h2")
print(b.text) '''  #o/p: Available Examples




'''
driver.get("https://example.com/")
a = driver.find_element("tag name","a")
print(a.text)''' # o/p: Learn more




'''
driver.get("https://example.com/")
a = driver.find_element("tag name","h1")
print(a.text)''' #o/p: Example Domain




'''driver.get("https://www.wikipedia.org/")
a=driver.find_element("tag name","h1")
print(a.text)'''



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


'''
driver.get("https://www.python.org/")
a=driver.find_elements("tag name","li")
print(a)
print(len(a))
for i in a:
    print(i.text)'''


'''
driver.get("https://www.python.org/")
a=driver.find_elements("tag name","a")
print(len(a))
for i in a:
    print(i.text)'''



#link text:-

#find element------->exactly one element
'''
driver.get("https://www.facebook.com/")
sleep(3)
driver.find_element("link text","Sign up").click()
sleep(3)'''

'''
driver.get("https://example.com/")
sleep(3)
driver.find_element("link text","Learn more")
sleep(2)'''

'''
driver.get("https://www.selenium.dev")
sleep(3)
driver.find_element("link text","Documentation")
sleep(3)'''

#find_element--------------->matching with 0 elements
'''driver.get("https://www.facebook.com/")
sleep(3)
driver.find_element("link text","sign up").click()
sleep(3)'''


'''
driver.get("https://www.python.org/")
sleep(3)
driver.find_element("link text","Donate").click()
sleep(3)
'''

#find_element---------------->matching with more than 1 element
'''
driver.get("https://www.w3schools.com/")
sleep(3)
driver.find_element("link text","Try it Yourself").click()
sleep(3)'''

#find_elements-------------->matching with exactly one element
'''
driver.get("https://www.facebook.com/")
sleep(3)
a=driver.find_elements("link text","Sign up")
print(a)
print(len(a))
for i in a:
    print(i.text)'''


#find_elements------>matching with 0 elements

'''
driver.get("https://www.w3schools.com/")
sleep(3)
a = driver.find_elements("link text","Try it Yourself")
print(len(a))
for i in a:
    print(i.text)'''



#find_elements--------------->matching with more than one element
'''driver.get("https://www.w3schools.com/")
a=driver.find_elements("link text","Try it Yourself")
sleep(3)
for i in a:
    i.click()  #clicking all try it ypurself option in webpage
    sleep(3)
'''
#-------------------------------------------------------------------

#partial link text:-

#find_element--------------------->matching with multiple elements
'''
driver.get("https://www.amazon.in/")
sleep(3)
driver.find_element("id","twotabsearchtextbox").send_keys("samsung mobile")
driver.find_element("id","nav-search-submit-button").click()
sleep(3)
driver.find_element("partial link text","Galaxy M07").click()
sleep(3)
'''


'''
driver.get("https://www.amazon.in/")
sleep(3)
driver.find_element("id","twotabsearchtextbox").send_keys("bikes")
driver.find_element("id","nav-search-submit-button").click()
sleep(3)
driver.find_element("partial link text","Royal Enfield Hunter 350").click()
sleep(3)
'''

#################################################################################################################################################

#css selectors:-

#in css selector we have
'''
1.universal selector(*)
2.id selector(#)
3.class selector(.)
4.tagname selector :- ("css selector","tag name")
5.tagname with attribute ("css selector","tagname[attribute = 'value'])
6.tagname with multiple attributes :- ("css selector","tagname[attribute = 'value'])
7.tagname with id
8.tagname with class
'''

#1.universal selector:-
#The universal selector (*) is used to select ALL elements on a webpage

'''
driver.get("https://www.facebook.com")
sleep(3)
a = driver.find_elements("css selector","*")
print(a)
for i in a:
    print(i.text)'''

'''
driver.get("https://demoqa.com")
sleep(3)
a = driver.find_elements("css selector","*")
print(a)
for i in a:
    print(i.text)'''



#2.id selector(#):-
# "#" represent id
#The ID selector (#) is used to select a single unique element based on its id attribute.

'''driver.get("https://www.facebook.com/")
sleep(4)
driver.find_element("css selector","#email").send_keys("arbin@gmail.com")
sleep(4)'''

'''
driver.get("https://www.pizzahut.co.in/account/otp")
sleep(3)
driver.find_element("css selector","#phone-field").send_keys("9876543210")
sleep(3)'''


#3.class selector(.):-
#The class selector (.) is used to select elements based on their class attribute.
'''
driver.get("https://www.pizzahut.co.in/account/otp")
sleep(4)
driver.find_element("css selector",".sc-fzokOt.kZxSHn").send_keys("987654321")
sleep(3)'''



# 4.tagname selector:-

#The tag name selector is used to select elements based on their HTML tag name
'''
driver.get("https://www.pizzahut.co.in/account/otp")
sleep(4)
driver.find_element("css selector",".sc-fzokOt.kZxSHn").send_keys("9876543219")
sleep(3)
driver.find_element("css selector","button").click()
sleep(3)'''

'''
driver.get("https://www.instagram.com/")
sleep(3)
driver.find_element("css selector","input").send_keys("ramya")
sleep(3)'''



# 5. TAGNAME WITH ATTRIBUTE

#👉 This means selecting an element using:
#   Tag name + attribute together

#syntax:-
''' tagname[attribute='value']  '''

'''
driver.get("https://www.instagram.com/")
sleep(3)
driver.find_element("css selector","input[name='email']").send_keys("ramya")
sleep(3)
driver.find_element("css selector","input[name='pass']").send_keys("123456")
sleep(3)'''

'''
driver.get("https://www.facebook.com/")
sleep(4)
driver.find_element("css selector","button[data-testid='royal-login-button'][type='submit']").click()
sleep(7)'''


#7.TAGNAME WITH ATTRIBUTE and tagname with multiple attribute

'''
driver.get("https://demoqa.com/automation-practice-form")
sleep(3)
driver.find_element("css selector","input[id='firstName']").send_keys("ramya")
sleep(3)
driver.find_element("css selector","input[id='lastName'][placeholder='Last Name']").send_keys("paladugula")
sleep(3)
driver.find_element("css selector","input[id='userEmail']").send_keys("paladugula@gmail.com")
sleep(3)
driver.find_element("css selector","input[name='gender'][value='Female']").click()
sleep(3)'''



#8.TAGNAME WITH ID:-

#In a CSS selector, combining a tag name with an ID is very simple

#syntax:-
'''tagname#id'''


'''
driver.get("https://www.facebook.com/")
sleep(4)
driver.find_element("css selector","input#email").send_keys("arbin")
sleep(7)'''


'''
driver.get("https://demowebshop.tricentis.com/register")
sleep(3)
driver.find_element("css selector","input#gender-female").click()
sleep(2)
driver.find_element("css selector","input#FirstName").send_keys("ramya")
sleep(2)'''



#9.TAGNAME WITH CLASS

# syntax:-
'''tagname.classnamevalue'''


'''
driver.get("https://www.google.com")
sleep(3)
driver.find_element("css selector","textarea.gLFyf").send_keys("selenium")
sleep(5)'''

####################################################################################################################################################################################################

#xpath:-

#xpath 2 types
'''
1.absolute xpath
2.relative xpath'''

#let's discuss about relative xpath
#basic xpath:-
'''
1.xpath by attribute          :- //tagname[@attribute = 'value']
2.xpath by text()             :- //tagname[text()='exact text']  (or) //tagname[.='exact text']
3.xpath by contains text()    :- //tagname[contains(text(),'partial_visible_text')]
4.xpath by contains attribute :- //tagname[contains(@attribute,'partial_attri_value')]
'''


#1.xpath by attribute :-
# syntax:-
'''//tagname[@attribute = 'value']'''

'''
driver.get("https://www.facebook.com/")
sleep(2)
driver.find_element("xpath","//input[@name='email']").send_keys("ramya@gmail.com")
sleep(3)
driver.find_element("xpath","//input[@name='pass']").send_keys("123456789")
sleep(2)
driver.find_element("xpath","//div[@role='none']").click()
sleep(3)'''



#2.xpath by text():-
# syntax:-
'''//tagname[text()='exact text']'''


'''
driver.get("https://www.facebook.com/")
sleep(2)
driver.find_element("xpath","//input[@name='email']").send_keys("ramya@gmailcom")
sleep(2)
driver.find_element("xpath","//input[@name='pass']").send_keys("123456789")
sleep(2)
driver.find_element("xpath","//span[text()='Log in']").click() ------------------------->XPATH BY TEXT()
sleep(2)'''


#example of xpath bt text() with 2 syntaxes
'''
driver.get("https://www.zomato.com/bangalore/delivery")
sleep(3)
driver.find_element("xpath","//div[.='Dining Out']").click()
sleep(2)
driver.back()
driver.find_element("xpath","//div[text()='Delivery']").click()
sleep(2)'''



#3.xpath by contains text() :-
# syntax:-
'''//tagname[contains(text(),'partial_visible_text')]'''

'''
driver.get("https://www.facebook.com/")
sleep(2)
driver.find_element("xpath","//button[contains(text(),'Log')]").click()
sleep(3)'''


'''driver.get("https://www.instagram.com/")
sleep(3)
driver.find_element("xpath","//span[contains(text(),'Ter')]").click()
sleep(3)
'''

'''
driver.get("https://demowebshop.tricentis.com/")
sleep(3)
driver.find_element("xpath","//a[contains(text(),'Computers')]").click()
sleep(3)'''



#XPATH BY CONTAINS TEXT AND INDEX
'''
driver.get("https://demowebshop.tricentis.com/")
sleep(3)
driver.find_element("xpath","(//a[contains(text(),'Books')])[3]").click()
sleep(3)'''



#XPATH BY CONTAINS ATTRIBUTE
#syntax:-
''' //tagname[contains(@attribute,'partial_attri_value')] '''


'''
driver.get("https://demowebshop.tricentis.com/")
sleep(3)

driver.find_element("xpath","//input[@id='pollanswers-3']").click()
sleep(3)
driver.find_element("xpath","//input[contains(@value,'Vot')]").click()
sleep(3)

driver.find_element("xpath","//input[contains(@id,'newsletter')]").send_keys("ramya@gmail.com")
driver.find_element("xpath","//input[contains(@id,'subscribe')]").click()
sleep(3)
'''

#------------------------------------------------------------------------------------------


#advance xpath:-


#########################################################################################################################

#PART-B

#1.HANDLING DROP DOWN:-

#to handle drop down we need to import select class
'''
from selenium.webdriver.support.select import Select
s=Select(dropdown_webelement)
'''

#LIST OF OPTIONS:-
'''
1.standard dropdown :- a drop down which is developed using select tag
2.non-standard dropdown :- the drop downs which are not created using <select> tag'''

#1.standard drop downs:-
'''
1.single select
2.multi select
3.deselecting  option in multiselect dropdown'''


#we can select drop down options using:-

#1.objectname.select_by_index() :-------------->indexing starting from 0
#2.objectname.select_by_visible_text()---------->selects option using visible text
#3.objectname.select_by_value():----------------->selects option using value attribute

#examples:-

'''
from selenium import webdriver
from time import sleep
from selenium.webdriver.support.select import Select
driver=webdriver.Chrome()
driver.maximize_window()'''


#1.single select:-

'''
driver.get("https://testautomationpractice.blogspot.com/?m=1")
sleep(2)

country= driver.find_element("id","country")
s = Select(country)

s.select_by_index(9)
sleep(3)
s.select_by_visible_text("Canada")
sleep(3)
s.select_by_value("germany")
sleep(3)'''



'''
driver.get("https://demoqa.com/select-menu")
sleep(3)

menu = driver.find_element("id","oldSelectMenu")
menu.click()  # we run with and without click

s = Select(menu)
s.select_by_index(10)
sleep(3)
s.select_by_visible_text("Yellow")
sleep(3)
s.select_by_value("5")
sleep(3)
'''

#Multiselect drop down
'''
driver.get("https://testautomationpractice.blogspot.com/?m=1")
sleep(2)
colors = driver.find_element("id","colors")
sleep(2)

s=Select(colors)
s.select_by_index(0)
sleep(2)
s.select_by_visible_text("Blue")
sleep(2)
s.select_by_value("yellow")
sleep(2)

selected_option = s.all_selected_options
for select in selected_option:
    print(select.text)'''


#deselect options in multi select drop down:-

#1.objectname.deselect_by_index() :-------------->indexing starting from 0
#2.objectname.deselect_by_visible_text()---------->selects option using visible text
#3.objectname.deselect_by_value():----------------->selects option using value attribute
#4.objectname.deselect_all():---------------------->deselect all selected options


'''
driver.get("https://demoapps.qspiders.com/ui/dropdown/multiSelect")
sleep(3)

dropdown = driver.find_element("id","select-multiple-native")
sleep(3)

s=Select(dropdown)
s.select_by_index(1)
sleep(3)
s.select_by_index(2)
s.select_by_index(3)
s.select_by_index(4)
s.select_by_index(5)
s.select_by_index(6)
s.select_by_visible_text("DANVOUY Womens T Shi...")
s.select_by_value("MBJ Women's Solid Short Sleeve Boat Neck V ")
sleep(3)

s.deselect_by_index(1)
s.deselect_all()
sleep(3)'''



#non-standard dropdowns:-
#without select tag

'''
driver.get("https://semantic-ui.com/modules/dropdown.html")
sleep(2)
driver.find_element("xpath","//div[contains(@class,'ui selection')]").click()
sleep(2)
driver.find_element("xpath","//div[text()='Female']").click()
sleep(2)
'''

'''
driver.get("https://www.htmlelements.com/demos/dropdownlist/multiple-selection/index.htm")
sleep(2)
countries = driver.find_element("id","dropDownList7126ActionButton")
countries.click()  # click is manditory

driver.find_element("xpath","//span[text() = 'Affogato']").click()
sleep(3)
driver.find_element("xpath","//span[text() = 'Americano']").click()
sleep(3)
driver.find_element("xpath","//span[contains(text(),'Caffé macchiato')]").click()
sleep(3)'''


#auto suggestions:-

'''
driver.get("https://www.amazon.in/")
sleep(2)
driver.find_element("id","twotabsearchtextbox").send_keys("iphone")
sleep(2)
a = driver.find_elements("xpath","//div[@class='s-suggestion-container']")
for i in a:
    print(i.text)'''

'''
driver.get("https://www.amazon.in/")
sleep(2)
driver.find_element("id","twotabsearchtextbox").send_keys("iphone")
sleep(2)
a = driver.find_elements("xpath","//div[@class='s-suggestion-container']")
for i in a:
    print(i.text)
for j in a:
    if "iphone 17" in j.text:
        j.click()
        break
sleep(4)
'''

################################################################################################################################################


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



'''
from selenium import webdriver
from time import sleep
from selenium.webdriver.common.action_chains import ActionChains
driver=webdriver.Chrome()
driver.maximize_window()'''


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


'''
driver.get("https://testautomationpractice.blogspot.com/")
sleep(3)
source = driver.find_element("id","draggable")
target = driver.find_element("id","droppable")
sleep(3)
action = ActionChains(driver)
action.drag_and_drop(source,target).perform()
sleep(4)
'''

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

###################################################################################################################################################


# handling iframe:-

#A webpage inside another webpage is called as frames/nested frames/embedded webpage.
# *to develop a frame developer will use <iframe> tag.

#we need to switch control from parent to child webpage will use following method.

#1st method:-
'''driver.switch.to.frame(arg)'''

#this method will accept 3 different arguments
'''
1. using indexing:------------------->driver.switch_to.frame(frame_index)
2.using name attribute of frame------->driver.switch_to.frame(name_attribute)
3.using webelement--------------------->driver.switch_to.frame(webelement)
'''

#2nd method:-
'''driver.switch_to.parent_frame()---->to switch control from child to own parent'''
# accepts no arguments

#3rd method:-
'''driver.switch_to.default_content()--->to switch back to main page/default page'''
# default page=the page where browser starts (outside all iframes)

'''
from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()
'''
'''
driver.get("https://demoqa.com/frames")
sleep(2)
driver.switch_to.frame("frame1")   #using name attribute
h1 = driver.find_element("xpath","//h1[text()='This is a sample page']")
print(h1.text)'''

'''
driver.get("https://demo.automationtesting.in/Frames.html")
sleep(2)
driver.switch_to.frame("SingleFrame")
driver.find_element("xpath","//input[@type='text']").send_keys("selenium")
sleep(5)'''


#nested frame example:-
'''
driver.get("https://demo.automationtesting.in/Frames.html")
sleep(2)

driver.find_element("xpath","//a[@href='#Multiple']").click()  #1st clicking iframe with in iframe
sleep(2)

outer_iframe = driver.find_element("xpath","//iframe[@src='MultipleFrames.html']")    #finding outer iframe using iframe tag
driver.switch_to.frame(outer_iframe)                                                  #switching to outer_frame
h5 = driver.find_element("xpath","//h5[text()='Nested iFrames']")
print(h5.text)

inner_frame = driver.find_element("xpath","//iframe[@src = 'SingleFrame.html']")    #finding inner frame
driver.switch_to.frame(inner_frame)                                                 #switch to inner frame
inner_text = driver.find_element("xpath","//h5[text()='iFrame Demo']")
print(inner_text.text)                                                                       #printing inner frame text
driver.find_element("xpath","//input[@type = 'text']").send_keys("selenium")         #entering text into the text field
sleep(4)


driver.switch_to.parent_frame()   #again switch to outer frame
print(h5.text)
sleep(4)

driver.switch_to.default_content()  #switch back to main page

'''

#############################################################################################################################################



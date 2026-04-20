#frame inside another frame is called as iframes
#control always present in main frame (parent frame)initially
#i cannot perfrom any actions on child frame
#for that i use iframes
#there is a method to swith.

#driver.switch_to.frame(0)
#it accept 1 argument

'''from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
'''
url1 = "https://demoqa.com/frames"
url2 = "https://demo.automationtesting.in/Frames.html"


# driver.get(url1)
# driver.maximize_window()
#
#
# driver.switch_to.frame("frame1")
# h1 = driver.find_element("xpath","//h1[text()='This is a sample page']")
# print(h1.text)


#----------------------------------------------------
# driver.get(url2)
# driver.maximize_window()

#single iframe
# driver.switch_to.frame("SingleFrame")
# driver.find_element("xpath","//input[@type='text']").send_keys("ABCD")
# sleep(3)

#------------------------------------------------------------
#Nested iframe
'''
driver.find_element("xpath","//a[@href='#Multiple']").click()
sleep(2)

outer_iframe = driver.find_element("xpath","//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(outer_iframe)
h5 = driver.find_element("xpath","//h5[text()='Nested iFrames']")
print(h5.text)


inner_iframe = driver.find_element("xpath","//iframe[@src='SingleFrame.html']")
driver.switch_to.frame(inner_iframe)
text_ = driver.find_element("xpath","//h5[text()='iFrame Demo']")
print(text_.text)
driver.find_element("xpath","//input[@type='text']").send_keys("ABCD")
sleep(3)
'''

#---------------------------------------------------------------------------
# Come back to main page:
# driver.switch_to.parent_frame()
# print(h5.text)


#-------------------------------------------------------------------------
'''
driver.switch_to.default_content()
driver.find_element("xpath","//a[@href='#Single']").click()
sleep(4)

driver.quit()'''


#######################################################################################################################################

#detailed notes by arbin mam

# HANDLING IFRAMES
# *A webpage inside another webpage is called as frames/nested frames/embedded webpage.
# *to develop a frame developer will use <iframe> tag.



# methods:-
# By default control will present in parent webpage, we need to switch control from
# parent to child webpage will use following method.


# 1st method:-
# driver.switch_to.frame(arg)------->to switch control from parent to child
#

# *driver.switch_to.frame() method will accept 3 different types of arguments,

# 1. using indexing
# syntax:- driver.switch_to.frame(frame_index)
#
# Index starts from 0
# Based on order of iframe in page
# Example
# First iframe --> index 0
# Second iframe --> index 1
#


# 2. using name attribute of frame:-
# syntax:- driver.switch_to.frame(name_attribute)
#
# Use iframe's name attribute value
# Example:-
# If iframe has name="login_frame"
# You switch using that value--->"login frame"
#
#
# 3. using webelement
# syntax:- driver.switch_to.frame(webelement)
#
# First locate iframe using Selenium store it in a variable
# Then pass that variable into switch_to.frame()
#
#
#
#
# 2nd method:-
# driver.switch_to.parent_frame()---->to switch control from child to own parent
# accepts no arguments
#
#
#
#
# 3rd method:-
# driver.switch_to.default_content()--->to switch back to main page/default page
# default page=the page where browser starts (outside all iframes)



#CODE FOR THE ABOVE THEORY:-

from selenium.webdriver import Chrome
from time import sleep
driver=Chrome()
driver.maximize_window()




driver.get("https://vinothqaacademy.com/iframe/")
sleep(3)
driver.switch_to.frame(0)  # using indexing
#driver.switch_to.frame("employeetable")  ## using name attribute of frame




##using web element
a=driver.find_element("xpath","//iframe[@title='Web Table']")
sleep(3)
#switching control from parent to child
driver.switch_to.frame(a)
driver.find_element("id","nameInput").send_keys("arbin")
sleep(3)




#switching control from child to parent
driver.switch_to.parent_frame()
driver.switch_to.frame(1)
driver.find_element("name","alertbox").click()
sleep(3)

driver.switch_to.default_content()



driver.quit()























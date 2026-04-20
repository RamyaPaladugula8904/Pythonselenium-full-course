#javascript alert: (pop-ups)

#alerts:

#alerts are kind of pop-ups
#alerts are not inspectable

'''
# to handle alerts we have to switch the driver or controll to that alert.
# then use the specific method'''
from tkinter.font import names

from selenium.webdriver.support.expected_conditions import alert_is_present

'''
syntax :- a = driver.switch_to.alert'''

#we have 3 types in java script alert
'''
1.simple alert : it is the alert where we find only one option "ok" (pop_ups)
2.prompt alert : it take data from user
3.conformation: if the alert is having 2 options (ok and cancel) then that is conformation alert
'''

### to handle prompt
'''
first switch control to that alert
var.send_keys("enter data")
var.accept()'''



from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()


#simple alert:

##clcik on simple alert,then click on pop-up "ok",then enter name?


driver.get("https://testautomationpractice.blogspot.com")
sleep(3)

driver.find_element("id","alertBtn").click()
sleep(3)

a = driver.switch_to.alert
a.accept()   #clicks ok pop-up
sleep(3)

driver.find_element("id","name").send_keys("ramya")
sleep(3)

driver.quit()

#--------------------------------------------------------------------------------------------

#clcik on conformation alert,then click on pop-up "ok",then enter name?

'''driver.get("https://testautomationpractice.blogspot.com")
sleep(3)

driver.find_element("id","confirmBtn").click()
sleep(3)

a = driver.switch_to.alert
a.accept()   #click ok
sleep(3)

driver.find_element("id","name").send_keys("ramya")
sleep(3)

driver.quit()'''

#-----------------------------------------------------------------------------------------

# click on cancel

#to click on cancel,.the method we use is "dismiss()"
'''
driver.get("https://testautomationpractice.blogspot.com")
sleep(3)

driver.find_element("id","confirmBtn").click()
sleep(3)

a = driver.switch_to.alert
a.dismiss()   #click cancel
sleep(3)
'''
#-----------------------------------------------------------------------------

#prompt alert:
'''
driver.get("https://testautomationpractice.blogspot.com")
sleep(3)

driver.find_element("id","promptBtn").click()
sleep(3)

a = driver.switch_to.alert
a.send_keys("hi ramya")
a.accept()
sleep(3)'''
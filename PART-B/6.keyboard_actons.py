#to handle keyboard actions we use keys class
#the above is the importing statements
# we use send_keys() method to perform keyboard actions

#syntax:-
#webelement.send_keys(keys.key_name)


'''
from time import sleep
from selenium import webdriver
from selenium.webdriver import ActionChains    #with or woithout action chains it will work.
from selenium.webdriver.common.keys import Keys
driver = webdriver.Chrome()
driver.maximize_window()'''


'''
driver.get("https://testautomationpractice.blogspot.com/")

actions = ActionChains(driver)

name = driver.find_element("id","name")
email = driver.find_element("id","email")
address = driver.find_element("id","textarea")
dropdown = driver.find_element("id","country")
'''

# name.send_keys("ABCD")
# sleep(3)
#
# name.send_keys(Keys.CONTROL + 'a')
# sleep(4)
# name.send_keys(Keys.CONTROL + 'c')
#
# email.send_keys(Keys.CONTROL + 'v')
# sleep(4)
# email.send_keys(Keys.CONTROL + 'a')
# sleep(3)
# email.send_keys(Keys.CONTROL + 'x')
# sleep(3)
#
# address.send_keys(Keys.CONTROL + 'v')
# sleep(3)
# address.send_keys(Keys.BACKSPACE)
# sleep(3)
# address.send_keys(Keys.CONTROL + 'a')
# address.send_keys(Keys.DELETE)
# sleep(3)

# name.send_keys(Keys.PAGE_DOWN)
# sleep(3)
# name.send_keys(Keys.PAGE_DOWN)
# sleep(4)
# dropdown.send_keys(Keys.PAGE_UP)
# sleep(3)

# actions.click(name)
# actions.pause(3)
# actions.key_down(Keys.SHIFT)
# actions.send_keys("XYZ")
# sleep(3)
#---------------------------------------------------------------------------------------------------

#backspace:
'''
driver.get("https://www.facebook.com/")
sleep(3)
a = driver.find_element("name","email")
a.send_keys("selenium")
sleep(3)
for i in range(5):
    a.send_keys(Keys.BACKSPACE)
    
sleep(3)'''

#wap to clear data without using clear ?
'''driver.get("https://www.facebook.com/")
sleep(3)
a = driver.find_element("name","email")
a.send_keys("selenium")
sleep(3)
a.send_keys(Keys.CONTROL + 'a')
sleep(3)
a.send_keys(Keys.DELETE)
sleep(10)'''

#wap to enter user name and copy to password?

'''driver.get("https://www.facebook.com/")
sleep(3)
username = driver.find_element("name","email")
password = driver.find_element("name","pass")
username.send_keys("selenium")
username.send_keys(Keys.CONTROL + 'a')
username.send_keys(Keys.CONTROL + 'c')
sleep(3)
password.send_keys(Keys.CONTROL + 'v')
sleep(3)'''

#scroll down:
'''driver.get("https://www.facebook.com/")
sleep(3)
a = driver.find_element("xpath","//a[text() ='Create ad']")
a.send_keys(Keys.PAGE_DOWN)

driver.quit()'''

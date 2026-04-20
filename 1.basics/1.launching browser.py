#LAUNCHING BROWSER: opening the browser

#syntax to launch chrome browser :

'''from selenium.webdriver import Chrome
object = Chrome()'''

#in the above syntax chrome is class
#creating an object to the class 2nd  line





from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)

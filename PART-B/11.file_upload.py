# file_upload:

from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()

##single file upload

'''driver.get("https://testautomationpractice.blogspot.com/")
sleep(4)

path = "C:\\Users\\pavan\\Desktop\\ramya\\Desktop\\python selenium\\3.web_element_methods.py"
driver.find_element("id","singleFileInput").send_keys(path)
sleep(4)
'''

#multiple file upload:

'''driver.get("https://testautomationpractice.blogspot.com/")
sleep(4)

path1 = "C:\\Users\\pavan\\Desktop\\ramya\\Desktop\\python selenium\\3.web_element_methods.py"
path2 = "C:\\Users\\pavan\\Desktop\\ramya\\Desktop\\python selenium\\4.dropdown.py"

driver.find_element("id","multipleFilesInput").send_keys(path1)
sleep(3)
driver.find_element("id","multipleFilesInput").send_keys(path2)
sleep(4)

driver.quit()'''


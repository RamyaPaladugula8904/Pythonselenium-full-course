#file_downloade


from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoapps.qspiders.com/ui/download")
sleep(3)

#only this website is asking to write somthing.so we are wrting.other wise we can directly download by inspect download button

driver.find_element("id","writeArea").send_keys("hi my name is ramya")
driver.find_element("id","downloadButton").click()  #inspect download button
sleep(3)

driver.quit()
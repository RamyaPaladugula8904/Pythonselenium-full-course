'''from selenium import webdriver
from selenium.webdriver.support.select import Select
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()
'''

#for drop down
#when select tag is there we cannot find element like before
#so that we need to import select
#here we can select options in 3 ways

#1.objectname.select_by_index()
#2.objectname.select_by_visible_text()
#3.objectname.select_by_value()


url1 = "https://testautomationpractice.blogspot.com/?m=1"
url2 ="https://semantic-ui.com/modules/dropdown.html"
url3 = "https://www.flipkart.com/"

#single select
'''
driver.get(url1)
country = driver.find_element("id","country")
country.click()        #with and without click also it will run
sleep(2)
option = Select(country)
option.select_by_index(9)  #index start from 0
sleep(3)
option.select_by_visible_text("Canada")
sleep(3)
option.select_by_value("germany")
sleep(3)'''
#-----------------------------------------------------------------------------------

#multiselect:
'''
driver.get(url1)
colors = driver.find_element("id","colors")
option = Select(colors)
option.select_by_index(1)
sleep(2)
option.select_by_value("green")
sleep(2)
option.select_by_visible_text("White")
sleep(2)

selected_options = option.all_selected_options
print(len(selected_options))
print([select.text for select in selected_options]) ''' #using list comprehension in python

#disselected:

'''
option.deselect_by_value("blue")
sleep(3)
option.deselect_all()
sleep(3)
print(option.is_multiple)

driver.quit()'''

#-----------------------------------------------------------------------------------------------------

#without select tag:

#if select tag is not there for drop down then how to do?
#here click option is compalsary


'''driver.get(url2)
driver.maximize_window()

dropdown = driver.find_element("css selector",".ui.selection.dropdown")
dropdown.click()
sleep(3)

driver.find_element("xpath","//div[text()='Female']").click()
sleep(3)'''

#--------------------------------------------------------------------------------
#Auto select dropdown

# driver.get(url3)
# sleep(4)
#
# search = driver.find_element("xpath","//input[@title='Search for Products, Brands and More']")
# search.send_keys("iphone")
# sleep(4)
#
# options = driver.find_elements("xpath","//div[@class='VDtK0l _1psv1ze2u']")
# for option in options:
#     if "iphone 13" in option.text:
#         option.click()
#         sleep(4)
#         break


driver.quit()




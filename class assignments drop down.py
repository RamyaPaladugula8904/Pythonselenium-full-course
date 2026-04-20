#drop down assignment

'''from selenium import webdriver
from selenium.webdriver.support.select import Select
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()'''

url1 = "https://practice.expandtesting.com/dropdown"
url2 = "https://www.htmlelements.com/demos/dropdownlist/multiple-selection/index.htm"
url3 = "https://www.flipkart.com/"

#single select:

'''driver.get(url1)

single_drop_down = driver.find_element("id","dropdown")
sleep(3)
option = Select(single_drop_down)
option.select_by_index(1)
sleep(3)
option.select_by_value("1")
sleep(3)
option.select_by_visible_text("Option 1")
sleep(3)


country = driver.find_element("id","country")
sleep(3)
option = Select(country)
option.select_by_index(12)
sleep(3)
option.select_by_value("AU")
sleep(3)
option.select_by_visible_text("Austria")
sleep(3)
'''
#---------------------------------------------------------------------------------------------------------------
#select tag  not there:

#example:1
'''
driver.get(url2)

select_items = driver.find_element("css selector",".smart-action-button")
select_items.click()  #  click is compalsary
sleep(3)

driver.find_element("xpath","//span[text() = 'Affogato']").click()
sleep(3)
driver.find_element("xpath","//span[text() = 'Americano']").click()
sleep(3)
driver.find_element("xpath","//span[contains(text(),'Caffé macchiato')]").click()
sleep(3)'''

#example-2:

'''
driver.get("https://www.tutorialspoint.com/selenium/practice/select-menu.php")

Multiselect_drop_down = (driver.find_element("css selector",".mbsc-textfield-tags-placeholder"))
Multiselect_drop_down.click()
sleep(3)

options = driver.find_elements("xpath","//div[contains(@class,'mbsc-scroller-wheel-item')]")
print(len(options))
for items in options:
    print(items.text)
'''
# driver.quit()








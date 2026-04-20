#task given in class:-
#go to myntra
#hover on genz
#select jackets under 899
#after select any two option
#i selected brand,discound
#next click on sort by.in that click on popularity
#next select anya 1 product
#after selecting web page opend in new window
#so switch to new window
#after switching to new window
#select size of the product
#next add product to bag



from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()



driver.get("https://www.myntra.com/")
sleep(3)

#mouse hover on genz:
genz = driver.find_element('xpath',"//a[text()='Genz']")
actions = ActionChains(driver)
actions.move_to_element(genz).perform()
sleep(3)


#click jackets under 899
driver.find_element('xpath',"//a[text()='Jackets Under ₹899']").click()
sleep(2)

#filter:
driver.find_element("xpath","//label[text()='Women']").click()
sleep(5)

#categories
# Aarika brand
driver.find_element("xpath", "//label[contains(.,'Aarika')]").click()
sleep(2)

# 50% discount
driver.find_element("xpath", "//label[contains(.,'50%')]").click()
sleep(3)


#sortby

driver.find_element("xpath","//div[@class='sort-sortBy']").click()
sleep(3)

driver.find_element("xpath","//label[text()='Popularity']").click()
sleep(3)

#selecting product:

driver.find_element("xpath", "(//li[contains(@class,'product-base')])[1]").click()
sleep(3)

# Switch to new tab
windows = driver.window_handles
driver.switch_to.window(windows[1])


#size selection:
driver.find_element("xpath","//div[@class = 'size-buttons-tipAndBtnContainer']").click()
sleep(2)


#add to bag:
driver.find_element("xpath","//div[contains(@class,'pdp-add-to-bag')]").click()
sleep(3)



#note:
'''
e example chese appudu genz hover chesthe oka drop down vasthundi.
but i am unable to inspect the drop down
at that time

1.first inspect chese appudu sources click cheyi
2.next genz medha course (hover) pettu drop down vasthadi
3.next neku kavalsina option medha course petti "F8" click cheyi
4.ela chesthe execution pause avuthadi
5.next normal ga appudu chese laga inspect cheyi
6.inspect medha click cheyi.element medha click cheyi.iipudu element inspect avuthadi
'''


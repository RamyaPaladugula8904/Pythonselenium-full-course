
from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()


#1.Open Amazon and print all category names

'''
driver.get("https://www.amazon.in/")
sleep(3)

menus = driver.find_elements("xpath", "//div[@id='nav-xshop']//a")

for menu in menus:
    if menu.text != "":
        print(menu.text)

driver.quit()'''

#2. Print top 10 movie names from IMDB Top 250

'''
driver.get("https://www.imdb.com/chart/top/")
sleep(3)

movies = driver.find_elements("xpath","//ul[contains(@class,'ipc-metadata-list')]//h3")
#or
#movies = driver.find_element("xpath","//h3")
sleep(3)

for i in range(10):
    print(movies[i].text)

driver.quit()'''


#3.all images of amazon?

'''from selenium import webdriver
from time import sleep

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
sleep(3)

images = driver.find_elements("tag name", "img")
print(len(images))

driver.quit()
'''


#4. Target first dropdown in that page and select first option
'''
driver.grt("https://demoqa.com/select-menu")
sleep(3)
driver.find_element("id","withOptGroup").click()
sleep(3)
driver.find_element("xpath","div//[text() = 'Group 1, option 1'']").click()
sleep(3)
driver.quit()'''

#5.print all the links in amazon
'''
driver.get("https://www.amazon.in/")
sleep(3)
links = driver.find_elements("tag name","a")
sleep(3)
for link in links:
    print(link.text)'''

#6.Print Auto Suggestions of any site
'''
driver.get("https://www.google.com/")
sleep(3)

driver.find_element(By.NAME, "q").send_keys("selenium")
sleep(3)

suggestions = driver.find_elements(By.XPATH, "//ul[@role='listbox']//li")

for s in suggestions:
    print(s.text)

driver.quit()'''



#From the “Accounts & Lists” section on the Amazon homepage, select the “Your Wish List” option.

'''
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from time import sleep

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.amazon.in/")
sleep(3)

menu = driver.find_element("id", "nav-link-accountList")
actions = ActionChains(driver)
actions.move_to_element(menu).perform()      #for mouse_hover we use move_to_element()
sleep(3)

driver.find_element("link text", "Your Wish List").click()
sleep(3)

driver.quit()
'''


#9.	Search Laptop and print all product titles.
'''
driver.get("https://www.amazon.in/")
sleep(3)
driver.find_element("id","twotabsearchtextbox").send_keys("laptop")
driver.find_element("id","nav-search-submit-button").click()
sleep(3)
titles = driver.find_elements(By.XPATH, "//h2//span")
for title in titles:
    if title.text != "":
        print(title.text)

driver.quit()'''


#10. Write a script to:
# Open https://www.demowebshop.tricentis.com
# Navigate to Books
# Add first book to cart
# Click Shopping Cart

'''
driver.get("https://demowebshop.tricentis.com/")
sleep(3)

driver.find_element("link text", "Books").click()
sleep(3)

driver.find_element("xpath","(//input[@value='Add to cart'])[1]").click()
sleep(3)

driver.find_element("link text", "Shopping cart").click()
sleep(3)

driver.quit()'''


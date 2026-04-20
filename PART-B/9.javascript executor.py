'''
from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()
'''




'''
1.scrollBy():
2.scrollTo(): here we pass 2 arguments x,y axis
3.scrollintoView()
4.scrollTo : with differnt argument.it scroll till bottom of page
'''

#-----------------------------------------------------------------------------------------
#1.scrollBy:
'''
we can perform the scrolling by using this method
it is used to scroll the window horizontally or vertically based on x and y corrdinates

i take 2 arguments

x ---> horizontal scroll
y----->vertical scroll

'''
#syntax:

#driver.execute_script("window.scrollBy(x,y);")
'''
driver.get("https://amazon.in/")
sleep(3)
driver.execute_script("window.scrollBy(0,1000);")
sleep(4)
driver.execute_script("window.scrollBy(0,1000);")
sleep(6)'''
#here it got to 1st 1000 and from 1000 to it move to 2nd 1000

#-----------------------------------------------------------------------------------------
#2.scrollTo:
#here we pass x,y axis as arguments
'''
driver.get("https://amazon.in/")
sleep(3)
driver.execute_script("window.scrollTo(0,1000);")
sleep(4)
driver.execute_script("window.scrollTo(0,1000);")
sleep(6)
'''
#execution
#first it move to 1st 1000.again go to top and movie to 2nd 1000

#example:3

'''driver.get("https://amazon.in/")
sleep(3)
driver.execute_script("window.scrollTo(0,5000);")
sleep(4)
driver.execute_script("window.scrollTo(0,-5000);") # negative means down to up
'''
#-----------------------------------------------------------------------------------------
#3.scrollintoView:
''' 
if we pass 'true' as the argument then it will scroll till the element comes to top view point
if we pass 'false' as the argument then it will scroll till the element comes to bottom'''

#syntax:

# driver.execute_script("arguments[0],scrollIntoView(true);",element1,element2)

#example:
'''
driver.get("https://amazon.in/")
sleep(3)
a = driver.find_element("xpath","//a[text()='Facebook']")
b = driver.find_element("xpath","//a[text() =  'See more from Amazon Live']")
sleep(3)
driver.execute_script("arguments[0].scrollIntoView(true);",a,b)
sleep(3)
'''
#-----------------------------------------------------------------------------------------
#4.scrollTo:

#here we provide different argument
#to scroll bottom of the page

#syntax:

#driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")

'''
driver.get("https://amazon.in/")
sleep(3)
driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
sleep(6)
'''
#-----------------------------------------------------------------------------------------

#click() : javascript click

#syntax:

# driver.execute_script("arguments[0].click();",a)

'''
driver.get("https://www.oracle.com/java/technologies/javase-jdk23-doc-downloads.html")
sleep(4)
driver.find_element("xpath","//a[@data-type = 'java']").click()
a = driver.find_element("xpath","//a[@class = 'download-file icn-download']")
sleep(3)
driver.execute_script("arguments[0].click();",a)  #syntax
sleep(5)

driver.quit()'''

#xpath:
#XPath = Path to find an element in a webpage.

#types of xpath:
'''
1.absolute xpath
2.relative xpath :start with double slash (//)
'''

#1.absolute xpath :

# it start from root of the project
# start with single slash (/)
#it is difficult to find

#2.relative xpath :
#start with double slash (//)

'''from selenium.webdriver import Chrome, ChromeOptions
from time import sleep
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.maximize_window()'''

url1 = "https://testautomationpractice.blogspot.com/"
url2 = "https://demowebshop.tricentis.com/login"

#relative xpath example:

#ekkada first // ichi next tag name ivvali here tag name is "a"
#then give [] brackets
#inside this brackets write @
# give attribute = 'value'


'''driver.get(url2)
driver.find_element("xpath","//a[@class='ico-register']").click()
sleep(3)

driver.find_element("xpath","//input[@id='gender-female']").click()
sleep(2)

#multiple attributes:

driver.find_element("xpath","//input[@name='FirstName' and @type='text']").send_keys("ABC")
sleep(2)'''

#----------------------------------------------------------------------------------

#text:

#1.find element with help of text
#inner text or inline text(visible text)


#1.take //
#2.write tag
#3.inside [] brackets write text() = 'text that is present'

'''driver.get(url2)
driver.find_element("xpath","//a[text()='Log in']").click()
sleep(2)

driver.find_element("xpath","//span[text()='Shopping cart']").click()
sleep(2)

driver.find_element("xpath","//a[text()='Register']").click()
sleep(2)

register = driver.find_element("xpath","//strong[text()='Your Personal Details']")
print(register.text)
'''
#--------------------------------------------------------------------------

#contains:
#it is used to take pat of the value

'''driver.get(url2)
driver.find_element("xpath","//a[contains(text(),'Computers')]").click()
sleep(2)
driver.find_element("xpath","//a[contains(text(),'Apparel')]").click()
sleep(2)
driver.find_element("xpath","//a[contains(@class,'register')]").click()
sleep(2)
driver.find_element("xpath","//input[contains(@id,'First')]").send_keys("ABCD")
sleep(2)
'''
#--------------------------------------------------------------------------


#starts-with:

'''driver.get(url2)
driver.find_element("xpath","//a[starts-with(@class,'ico-reg')]").click()
sleep(2)
driver.find_element("xpath","//input[starts-with(@name,'Last')]").send_keys("ABCD")
sleep(2)
'''

#driver.quit()

#--------------------------------------------------------------------------

#indexing:

'''driver.get(url1)

driver.find_element("xpath","(//input[@class = 'form-control'])[2]").send_keys("abc@gmail.com")
sleep(3)
driver.find_element("xpath","(//input[@class = 'form-control'])[3]").send_keys("123456789")'''

#----------------------------------------------------------------------------------------------------

#parent:

#here 1st we find child
#then we find parent

'''
driver.get(url1)
driver.find_element("xpath","//input[@id='name']/parent::div")
driver.find_element("xpath","//th[text()='BookName']/parent::tr")
driver.find_element("xpath","//textarea[@id='textarea']/parent::div")
phone = driver.find_element("xpath","//div[@class='form-group'][1]/child::label[3]")
print(phone.text)'''
#----------------------------------------------------------------------------------------------------

#child:

#1st we find parent
#then we find child
#here we use indeing.
#but don't use indexing all the time.in rare cases wehave to use indexing.when it is dificult to find uniquly

'''
driver.get(url1)
driver.find_element("xpath","//div[@class='form-group'][2]/child::textarea").send_keys("This is python class")
sleep(3)
address = driver.find_element("xpath","//div[@class='form-group'][2]/child::label")
print(address.te
h1 = driver.find_element("xpath","//div[@class='titlewrapper']/child::h1")
print(h1.text)'''

#----------------------------------------------------------------------------------------------------


#following-sibbling:
#means next siblings

'''
driver.get(url1)
value = driver.find_element("xpath","//td[text()='Amod']/following-sibling::td[1]")
print(value.text)
price = driver.find_element("xpath","//td[text()='Animesh']/following-sibling::td[2]")
print(price.text)'''
#----------------------------------------------------------------------------------------------------

#preceding-sibling:
#preceding sibiling means before sibbling
'''
driver.get(url1)
bookname1 = driver.find_element("xpath","//td[text()='Animesh']/preceding-sibling::td")
print(bookname1.text)
bookname2 = driver.find_elements("xpath","//td[text()='Amit']/preceding-sibling::td")
print(type(bookname2))
print(bookname2)

for book in bookname2:
    print(book.text)'''
#----------------------------------------------------------------------------------------------------

#ancestor:

#ancestor means tag before tags.parent,before parent,before parent tags so on....
'''
driver.get(url1)
table1 = driver.find_element("xpath","//th[text()='BookName']/ancestor::table")
print(table1.get_attribute("name"))
table2 = driver.find_element("xpath","//th[text()='Memory (MB)']/ancestor::table")
print(table2.get_attribute("id"))'''

#----------------------------------------------------------------------------------------------------

#descendant:
#descendent means opposite to ancestor.
#after tags
'''
driver.get(url1)
tr1 = driver.find_elements("xpath","//table[@name='BookTable']/descendant::tr")
print(len(tr1))
tr2 = driver.find_elements("xpath","//table[@name='BookTable']/descendant::tr[2]/descendant::td")
for tr in tr2:
    print(tr.text)


driver.quit()
'''








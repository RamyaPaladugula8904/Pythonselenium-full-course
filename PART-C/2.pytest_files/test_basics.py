#PYTEST:-

#pytest is the unit testing frame work
#testing the small portion of the code is called unit testing
#with the help of pytest we do unit testing

#if i follow the rules of function.to execute the function no need to call any class,or no need to creta object for class
#to execute the function.automatically pytest will execute

#---------------------------------------------------------------------------------
#rules:

#1.filename should start with test_ or end with _test

'''example: test_filname.py or  filename_test.py'''

#2.function name start with test_

'''
example:

def test_function():
   pass'''

#3.class name start with Test (capital "T")

'''example:
class TestClassname:
   pass'''

#-------------------------------------------------------------------------

#normal function in python:

''''def login():
   print("login executing")

login()
'''

#oops concept code

'''
class Sample:                  #create class
   def login(self):                # create method (function inside a class is called method)
       print("login executing")

ob=Sample()     #object creation (object = class_name())
ob.login()      # calling a method (object.method())

'''
#--------------------------------------------------------------------------------------------------------

##to execute
##right click----->Open in----->Terminal
##pytest test_filename.py -vs
##if the above command is not working then type this command--->py -m pytest test_filename.py -vs
##-v--->verbosity(it prints whether my test case is failed or passed)
##-s--->scripting(it is responsible for printing the print statements present in side my test function)

#--------------------------------------------------------------------------------------------------------

#2nd rule:

#pytest rules,function start with test_.it execute automatically

import pytest
#1
'''
def test_login():
    print("login executing")


def test_logout():
   print("logout executing")


def test_signin():
   print("sign in executing")'''

#2
'''def test_login():
   print("login executing")


def test_logout():
   print("logout executing")


def signin():                        #this will not execute beacause according to rules  function name as :- test_function()
   print("sign up")'''     #if we didn't follow the rule pytest cannot recognize.even though there is an error

#----------------------------------------------------------------------------------------------------------------------
#3.
#nested function: in case of nested function.pytest cannot recognize inner function,only outer function will execute
'''
def test_login():
   print("login executing")
   def test_logout():         #logout will note execute because it is nested function
      print("logout executing")'''

#----------------------------------------------------------------------------------------------------------------------------------------
#4.
# note: when we call the test_function,the execution will happen twice
#1st normally it execute because we are calling a function
#2nd pytest will execute
'''
def test_login():
    print("login executing")


def test_logout():
   print("logout execute")


def test_signin():
   print("sign in executing")

test_login()
test_logout()
test_signin()'''
#----------------------------------------------------------------------------------------------------

#5.
#we should not pass arguments in pytest manually it throw error
# test_function will not take arguments
#it accept only fixtures as an argument
'''
def test_add(a,b):
    print(a+b)

test_add(2,3)'''

#-----------------------------------------------------------------------------------------------
#6.

'''
def test_login():
    print("login executing")

def test_login():
    print("good morning")'''

#login overwrite with good morning.because same function name
#note:- whenever there are multiple test_functions with the same test_function name,pytest
# will always consider the latest test_function

#output:

# collected 1 item
#
# test_basics.py::test_login good morning
# PASSED





#---------------------------------------------------------------------------------------------
####################################################################################################################################################
#class example:-
#1.
'''
class TestSample:
    def test_login(self):
        print("login executing")

    def test_logout(self):
        print("logout executing")

    def test_sigin(self):
        print("sigin executing")'''

#output:-

'''
collected 3 items

test_basics.py::TestSample::test_login login executing
PASSED
test_basics.py::TestSample::test_logout logout executing
PASSED
test_basics.py::TestSample::test_sigin sigin executing
PASSED'''

#2.
'''
class Sample:        
    def test_login(self):
        print("login executing")

    def test_logout(self):
        print("logout executing")

    def test_sigin(self):
        print("sigin executing")'''

#output:-

'''collected 0 items  '''

#classname is not following th pytest rule.so it is not executed

#3.
'''
class TestSample:        
    def login(self):
        print("login executing")

    def logout(self):
        print("logout executing")

    def sigin(self):
        print("sigin executing")'''

#functions are not following pytest rules
#output:-
'''collected 0 items'''


#4.
'''
class TestSample:
    def test_login(self):
        print("login executing")

    def test_logout(self):
        print("logout executing")

    def test_signin(self):
        print("sigin executing")

s=TestSample()
s.test_login()
s.test_logout()
s.test_signin()'''

#output:-

#2 times execution is going to happend

'''
collecting ... login executing
logout executing
sigin executing
collected 3 items                                                       


test_basics.py::TestSample::test_login login executing
PASSED
test_basics.py::TestSample::test_logout logout executing
PASSED
test_basics.py::TestSample::test_signin sigin executing
PASSED'''


#5th.
'''
class TestSample:
    def test_login(self):
        print("login executing")

    def test_login(self):
        print("logout executing")'''

#output:-

'''
1 execute -----> same function name.so it over write

logout executing was executed'''

####################################################################################################################################################

#----------------------------------------------------------------------------------------------------------------------------------------
#PAGE OBJECT MODEL:

#in page object model for each page we create one class.
#for each web element we create one method.

#page object model:

#1.each webpage we create  1 class
#example for facebook application
#for login page i create one class
#how many pages i want to test  that many classes we create

#inside web page we had web elements.for each and evey web element we create a method

#----------------------------------------------------------------------------------------------------------------------------------

#lets see withe help of pytest how to execute files

from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demowebshop.tricentis.com/")
sleep(3)

class TestRegister:
    def test_register_link(self):
        driver.find_element("xpath","//a[.='Register']").click()
        sleep(2)

    def test_gender_button(self):
        driver.find_element("id","gender-female").click()
        sleep(2)

    def test_Fname(self):
        driver.find_element("id", "FirstName").send_keys("lakshmi")
        sleep(2)

    def test_Lname(self):
        driver.find_element("id","LastName").send_keys("paladugula")
        sleep(2)

    def test_email(self):
        driver.find_element("id", "Email").send_keys("pavan@gmail.com")
        sleep(2)

    def test_password(self):
        driver.find_element("id", "Password").send_keys("1234567890")
        sleep(2)

    def test_cpassword(self):
        driver.find_element("id", "ConfirmPassword").send_keys("1234567890")
        sleep(2)

    def test_register_button(self):
        driver.find_element("id", "register-button").click()
        sleep(2)

    # def test_logout(self):
    #     driver.find_element("xpath","//a[.='Log out']").click()
    #     sleep(2)


class TestLogin:

    def test_login_link(self):
        driver.find_element("link text","Log in").click()
        sleep(2)

    def test_email(self):
        driver.find_element("id","Email").send_keys("pavan@gmail.com")
        sleep(2)

    def test_password(self):
        driver.find_element("id", "Password").send_keys("1234567890")
        sleep(2)

    def test_RememberMe(self):
        driver.find_element("id", "RememberMe").click()
        sleep(2)


    def test_login_button(self):
        driver.find_element("xpath", "//input[@value='Log in']").click()
        sleep(2)



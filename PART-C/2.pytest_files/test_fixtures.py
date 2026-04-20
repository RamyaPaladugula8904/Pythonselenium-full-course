#decorators:
import pytest

#A decorator adds extra behavior to a function without changing the original function code
'''
def A():
    print("open insta")     #pre task
    print("login insta")    #pre task
    print("upload photo")   #main task
    print("logout insta")   #post task


def B():
    print("open insta")   #before main task is pretask
    print("login insta")
    print("upload reel")   #main task
    print("logout insta")  #after main task it is post task


def C():
    print("open insta")
    print("login insta")
    print("scroll")        #main task
    print("logout insta")

def D():
    print("open insta")
    print("login insta")
    print("comment")    #main task
    print("logout insta")

A()
B()
C()
D()
'''

#insted of writing like this we use decorators
#in decorators i am writing pre task,post task one time
#i am writing main task in one function

#if pre task and post task are same then we use decorators


#syntax:
'''
def dec_function(func):
    def_inner():
       pre task
       call main task
       post task
    return inner
    
@deco_func
def func1():
    pass

@deco_func
def func2():
    pass'''



def decorator_function(functions):
    def inner():                # this a normal function to that i add decorator
        print("open insta")
        print("login insta")
        functions()
        print("logout insta")
    return inner

#nenu decorator lekunda run chesthe only (open,login,logout) output isthadi normal function
#naku pina unnatu kavali output (pretask,main task,posttask) to that i use decorator

#all the common functionality i keep a side (open,login,logout)
#the only main task i write in function


'''
@decorator_function
def A():                    # A is passed as argument to above decorator_function(func)
    print ("upload phot")
A()


@decorator_function      
def B():                        #seperate function for main task
    print ("upload reels")

B()

@decorator_function
def C():
    print ("scroll  insta")

C()

@decorator_function
def D():
    print ("scroll  insta")

D()
'''



####################################################################

#fixtures :

#fixtur function is only performing pre task and post task
#it is a kind of decorator,it will execute the test cases before and after each test function
#or test cases or test module

#for fixtures we use:

'''
@pytest.fixture ------> should be marked for fixture function
'''

#fixture is a (decorator function) it should never start with the "test" keyword





#-------------------------------------------------------------------------------------------------------------------
# fixture syntax:-

'''
@pytest.fixture
def fixture_func():    #---> fixture
    pass               # pre task(set-up operation) write here


def test_func(fixture_func):  #main task
    pass

def test_func2(fixture_func):  #main task  #into the main task we pass fixture_func as agument
    pass'''

#-------------------------------------------------------------------------------------------------------------------------------
#fixture code:

#important note:

#fixture is used to perform pre and post task
#fixture will not get execute
#test_function will get execute
#fixture will be applied to that test functions



#--------------------------------------------------------------------------------


#test_function always perform main task
#fixture perform pre and post task

'''in selenium we called pre task as set-up operation
post task  called as teardown operation'''
#------------------------------------------------------------------------------------------------

#1.

import pytest
'''
@pytest.fixture()
def greet():
    print("good morning")   #pre task(set-up operatons)

def test_login(greet):         #test_function()
    print("login execution")   #main task

def test_logout(greet):
    print("log out")        #main task
'''

#output:
'''
collected 2 items                                                

test_fixtures.py::test_login good morning
login execution
PASSED
test_fixtures.py::test_logout good morning
log out
PASSED'''

#-------------------------------------------------------------------------

#2.

'''
@pytest.fixture()
def greet():                 #fixture
    print("good morning")   #pre task

def test_login(greet):         #test_function()
    print("login execution")   #main task

def test_logout(greet):
    print("log out")

def test_signin(greet):
    print("signin executing") ''' #main task

#output

'''
good morning
login executing

good morning
logout executing

good morning
signin executing'''

#3.--------------------------------------------------------------------------------------------

'''
@pytest.fixture()
def greet():
    print("good morning")

def test_login(greet):
    print("login executing")

def test_logout():    #here i didn't pass greet.to this test_function.fixture will not apply
    print("logout executing")''' #normally logout get executed without fixture

#output: goodmorning,login executing ,logout executing

#since we are not passing greet(fixtur func) to test_logout,fixture will not get applied for logout

#-----------------------------------------------------------------------------------

#4.
'''
@pytest.fixture()
def greet():
    print("good morning")

def test_login(greet):
    print("login executing")

def test_logout():
    print("logout executing")  #only test_function() will execute because we didn't pass (greet) fixture to it 

def test_signin(greet):
    print("signin executing")'''

#output:

'''
good morning
login executing
logout executing  
good morning
sigin executing
'''





#-----------------------------------------------------------------------------------------------

'''
before yield pretask called as set-up operation in selenium
after yield post task called as teardown operation '''

#sntax:

#to perform
#pretask ,main task ,post task syntax:

'''
@pytest.fixture()
def fixture_fun():
    pass     #here  pre task will get executed
    yield    #it pause the execution.it go and exeute the test_function(main task)
    pass     #here post task will get executed

def test_function(fixture_fun):
    pass   #main task'''

#before yield: pre task
#after yield: post task
#---------------------------------------------------------------------------------------------------------------------

#1.

'''
@pytest.fixture()
def greet():
    print("good morning")   #set-up operation
    yield
    print("good night")     #tear down opeartion

def test_login(greet):
    print("login executing")
'''
#output:

'''
good morning
login executing
good night
'''
#---------------------------------------------------------------------

#2.
'''
@pytest.fixture()
def greet():
    print("good morning")
    yield
    print("good night")

def test_login(greet):
    print("login executing")

def test_logout(greet):
    print("logout executing")'''



#output:

'''test_fixtures.py::test_login good morning
login executing
PASSEDgood night

test_fixtures.py::test_logout good morning
logout executing
PASSEDgood night
'''

#-------------------------------------------------------------------------------------
'''
import pytest

@pytest.fixture()
def greet():
    print("good morning")
    yield
    print("good night")


def test_login(greet):
    print("login executing")


def test_logout(greet):
    print("logout executing")


def test_signin(greet):
    print("signin executing")'''

#output
'''
good morning
login executing
good night

good morning
logout executing
good night

good morning
sigin executing
good night

'''
#-------------------------------------------------------------------------------------------------------------------

#before yield: pre task (setup operation)
#after yield: post task (teardown operation)


import pytest
'''
@pytest.fixture()
def greet():
    print("hi") '''  # this is set-up operation


'''
@pytest.fixture()
def greet():
    yield
    print("hi") '''     #teardown operation

#----------------------------------------------------------------------------------------
'''
import pytest

@pytest.fixture()
def greet():
    print("good morning")    #setup operation
    yield
    print("good night")      #teardown operation


def test_login():          #fixture not applied (greet) not passed as argument
    print("login executing")


def test_logout(greet):
    print("logout executing")


def test_signin(greet):
    print("signin executing")

'''
#output:

'''
login executing   

good morning
logout executing
good night

good morning
signin executing
good night'''

#-------------------------------------------------------------------------------------

#example with 2 fixtures
'''
import pytest

@pytest.fixture()
def greet():
    print("good morning")
    yield
    print("good night")

@pytest.fixture()
def sample():
    print("sample function")


def test_login(sample):
    print("login executing")

def test_logout(greet):
    print("logout executing")

def test_signin(greet):
    print("signin executing")
'''

#output:
'''
sample function
login executing;

good morning
logout executing
good night

good morning
signin executing
good night'''

#----------------------------------------------------------------------------

#autouse: it is an optional argument of fixture
#when we give autouse=True by default the fixture will be applied to for all the test_functions present inside that module

#autouse=True aani isthe manam fixture ne test_function loki pass cheyakkar ledhu automatic ga theskuntadi
#autouse ivvaka pothe kanaka test_function loki fixture pass cheyali as an argument




import pytest
'''
@pytest.fixture(autouse=True)
def greet():
    print("good morning")    #setup operation
    yield
    print("good night")      #teardown operation


def test_login():
    print("login executing")


def test_logout():
    print("logout executing")


def test_signin():
    print("signin executing")
'''


#output:
'''
good morning
login executing
good night

good morning
logout executing
good night

good morning
sigin executing
good night'''

#----------------------------------------------------------------------------------------------------------
'''
@pytest.fixture()
def greet():
    print("good morning")
    yield
    print("good night")

class TestSample:              #if we write function inside a class,manditatory we pass self as argument
    def test_login(self,greet):
        print("login executing")

    def test_logout(self,greet):
        print("logut executing")

    def test_signin(self,greet):
        print("signin executing")
'''

#output:
'''
good morning
login executing
good night

good morning
logout executing
good night

good morning
sigin executing
good night'''

#-----------------------------------------------------------------------------------------------------

'''
@pytest.fixture()
def greet():
    print("good morning")
    yield
    print("good night")

class TestSample:              
    def test_login(self,greet):
        print("login executing")

    def test_logout(self):
        print("logut executing")

    def test_signin(self,greet):
        print("signin executing")'''

#output:
'''
good morning
login executing
good night

logout executing

good morning
sigin executing
good night'''

#------------------------------------------------------------------------------------------

#here we didn't use  fixture in test_function  and no autouse so it work like a normal function
'''
@pytest.fixture()
def greet():
    print("good morning")
    yield
    print("good night")

class TestSample:
    def test_login(self):
        print("login executing")

    def test_logout(self):
        print("logut executing")

    def test_signin(self):
        print("signin executing")
'''
#output:
'''
login executing
logut executing
signin executing
'''

#---------------------------------------------------------------------------------------------
'''
@pytest.fixture(autouse=True)
def greet():
    print("good morning")    #setup operation
    yield
    print("good night")      #teardown operation

class TestSample:
    def test_login(self):
        print("login executing")


    def test_logout(self):
        print("logout executing")


    def test_signin(self):
        print("signin executing")
'''

'''
good morning
login executing
good night

good morning
logout executing
good night

good morning
sigin executing
good night'''

#---------------------------------------------------------------------------------------------

#scope :- when we give scope=class the fixture will applied to entire class

#example:

#apply fixture for entire class
#to do like that pass
'''scope = class'''
#fixture will applied to entire class if i pass scope = class


'''
@pytest.fixture(autouse=True,scope='class')
def greet():
    print("good morning")    #setup operation
    yield
    print("good night")      #teardown operation

class TestSample:
    def test_login(self):
        print("login executing")


    def test_logout(self):
        print("logout executing")


    def test_signin(self):
        print("signin executing")'''

#output:  ekkada fixture individual ga apply avva kunda entir class ki apply avuthndi.
# just because we pass scope parameter

#before examples fixture will apply to individual function
#here fixture will apply to individual class because we pass scope
#here we had only 1 class TestSample in this example

'''
good morning

login ececuting
logout executing
signin executing

good night'''

#--------------------------------------------------------------------------------------------------------------------


#if we didn't pass scope argument the it will take scope='function'
#that means the fixture will applied to individual test_function

'''
@pytest.fixture(autouse=True,scope='class')
def greet():
    print("good morning")    #setup operation
    yield
    print("good night")      #teardown operation

class TestSample:
    def test_login(self):
        print("login executing")


    def test_logout(self):
        print("logout executing")


    def test_signin(self):
        print("signin executing")


class TestSample2:
    def test_login(self):
        print("login executing")


    def test_logout(self):
        print("logout executing")


    def test_signin(self):
        print("signin executing")'''

#output

'''
good morning
login ececuting
logout executing
signin executing
good night


good morning
login executing
logout executing
signin executing
good night'''

#----------------------------------------------------------------------------------------------------------------------------------

#if scope=module the fixture will applied to entire file
'''scope = 'module'
'''


'''
@pytest.fixture(autouse=True,scope='module')
def greet():
    print("good morning")    #setup operation
    yield
    print("good night")      #teardown operation

class TestSample:
    def test_login(self):
        print("login executing")


    def test_logout(self):
        print("logout executing")


    def test_signin(self):
        print("signin executing")


class TestSample2:
    def test_login(self):
        print("login executing")


    def test_logout(self):
        print("logout executing")


    def test_signin(self):
        print("signin executing")'''

#output:

'''
good morning

login executing
logout executing
sigin executing
login executing
logout executing
sigin executing

good night
'''

#----------------------------------------------------------------------------------------------------------------------------





#realtime example:
'''
registration
import selenium
open browser
enter url
register urself     
close browser


logging
open browser
enter url
login urself
close browser


#see the common functionaliy in both registration and login

import
open browser
enter url
close browser

#here we will use fixture

pre task :- import
            open browser
            enter url
            
main task :- login
             register

post task :-  close browser
 '''

#------------------------------------------------------------------------------------------------------------


#example-1
'''
from time import sleep

import pytest
@pytest.fixture(scope='class')              #scope apply for individual class
def setup():
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.get("https://demowebshop.tricentis.com/")
    sleep(5)
    yield driver               #return driver
    driver.close()    #post task (teardown)


class TestRegister:
    def test_register_link(self,setup):                        #we pass only fixture as argument it is a rule ;here setup is a fixture
        setup.find_element("link text", "Register").click()    #setup = driver
        sleep(2)

    def test_gender(self,setup):
        setup.find_element("id","gender-female").click()
        sleep(2)

    def test_Fname(self,setup):
        setup.find_element("id","FirstName").send_keys("ramya")
        sleep(2)

    def test_Lname(self,setup):
        setup.find_element("id","LastName").send_keys("paladugula")
        sleep(2)

    def test_email(self, setup):
        setup.find_element("id", "Email").send_keys("ramya@gmail.com")
        sleep(2)

    def test_password(self, setup):
        setup.find_element("id", "Password").send_keys("1234567890")
        sleep(2)

    def test_cpassword(self, setup):
        setup.find_element("id", "ConfirmPassword").send_keys("1234567890")
        sleep(2)


    def test_register_button(self, setup):
        setup.find_element("id", "register-button").click()
        sleep(2)


class TestLogin:
    def test_login_link(self,setup):
        setup.find_element("link text","Log in").click()
        sleep(2)

    def test_email(self,setup):
        setup.find_element("id","Email").send_keys("ramya@gmail.com")
        sleep(2)

    def test_password(self, setup):
        setup.find_element("id", "Password").send_keys("1234567890")
        sleep(2)

    def test_RememberMe(self, setup):
        setup.find_element("id", "RememberMe").click()
        sleep(2)


    def test_login_button(self, setup):
        setup.find_element("xpath", "//input[@value='Log in']").click()
        sleep(2)'''


#output:-

'''
collected 13 items                                                                                                                                           

test_fixtures.py::TestRegister::test_register_link PASSED
test_fixtures.py::TestRegister::test_gender PASSED
test_fixtures.py::TestRegister::test_Fname PASSED
test_fixtures.py::TestRegister::test_Lname PASSED
test_fixtures.py::TestRegister::test_email PASSED
test_fixtures.py::TestRegister::test_password PASSED
test_fixtures.py::TestRegister::test_cpassword PASSED
test_fixtures.py::TestRegister::test_register_button PASSED
test_fixtures.py::TestLogin::test_login_link PASSED
test_fixtures.py::TestLogin::test_email PASSED
test_fixtures.py::TestLogin::test_password PASSED
test_fixtures.py::TestLogin::test_RememberMe PASSED
test_fixtures.py::TestLogin::test_login_button PASSED
'''



#example-2:-

'''
from time import sleep

import pytest
@pytest.fixture(scope='class')
def sample():

    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    sleep(4)

    yield driver

    driver.quit()


class TestLogin:

    def test_username(self, sample):
        sample.find_element('name', 'username').send_keys('Admin')
        sleep(2)

    def test_password(self,  sample):
        sample.find_element('name', 'password').send_keys('admin123')   
        sleep(2)

    def test_login_button(self,  sample):
        sample .find_element('xpath', "//button[@type='submit']").click()
        sleep(3)
'''



#example-3

'''from time import sleep

import pytest
@pytest.fixture(scope = 'class')

def greet():
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    sleep(3)

    yield driver

    driver.quit()

class Test_Registration:

    def test_name(self,greet):
        greet.find_element("id",'firstName').send_keys("ramya")
        sleep(2)

    def test_Lname(self,greet):
        greet.find_element('id','lastName').send_keys("paladugula")
        sleep(2)

    def test_email(self,greet):
        greet.find_element('id','userEmail').send_keys('ramya@gmail.com')
        sleep(2)

    def test_gender(self,greet):
        greet.find_element('xpath',"//input[@value='Female']").click()
        sleep(2)

    def test_mobile(self,greet):
        greet.find_element('id','userNumber').send_keys('9876543234')
        sleep(2)

    def test_submit(self,greet):
        greet.find_element('id','submit').click()
        sleep(2)
'''





